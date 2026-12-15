"""Đối chiếu thành tiền và thuế báo giá VND theo từng dòng."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import json
from pathlib import Path
import sys

ONE_DONG = Decimal("1")
HUNDRED = Decimal("100")


def number(value, field, *, nonnegative=True):
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{field}: cần số hợp lệ")
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"{field}: cần số hợp lệ") from exc
    if not result.is_finite() or (nonnegative and result < 0):
        raise ValueError(f"{field}: số nằm ngoài phạm vi cho phép")
    return result


def vnd(value):
    return int(value.quantize(ONE_DONG, rounding=ROUND_HALF_UP))


def calculate(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get("items"), list) or not payload["items"]:
        raise ValueError("items phải là danh sách có ít nhất một hạng mục")
    lines, flags, used = [], [], set()
    for index, raw in enumerate(payload["items"], 1):
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"].strip():
            raise ValueError(f"Hạng mục {index}: thiếu mã id")
        item = raw["id"].strip()
        if item in used:
            raise ValueError(f"Mã trùng: {item}")
        used.add(item)
        qty = number(raw.get("quantity"), f"{item}.quantity")
        rate = number(raw.get("unit_price"), f"{item}.unit_price")
        vat_rate = number(raw.get("vat_percent"), f"{item}.vat_percent")
        if qty == 0 or vat_rate > HUNDRED:
            raise ValueError(f"{item}: số lượng phải lớn hơn 0, thuế suất từ 0 đến 100")
        gross = vnd(qty * rate)
        supplied = vnd(number(raw["net_amount"], f"{item}.net_amount")) if "net_amount" in raw else None
        adjustment = vnd(number(raw.get("adjustment", 0), f"{item}.adjustment", nonnegative=False))
        computed = gross - adjustment
        net = supplied if supplied is not None else computed
        if net < 0:
            raise ValueError(f"{item}: thành tiền không thể âm")
        if supplied is not None and "adjustment" in raw and supplied != computed:
            flags.append(f"{item}: thành tiền đã cho {supplied} khác kết quả theo điều chỉnh {computed}")
        tax = vnd(Decimal(net) * vat_rate / HUNDRED)
        lines.append({"id": item, "gross": gross, "adjustment": gross - net, "net": net, "vat": tax, "total": net + tax})
    totals = {"subtotal": sum(x["net"] for x in lines), "vat": sum(x["vat"] for x in lines), "total": sum(x["total"] for x in lines)}
    declared = payload.get("declared", {})
    if not isinstance(declared, dict) or any(key not in totals for key in declared):
        raise ValueError("declared chỉ nhận subtotal, vat và total")
    for key, value in declared.items():
        expected = vnd(number(value, f"declared.{key}"))
        if totals[key] != expected:
            flags.append(f"{key}: tổng đã cho {expected} khác tổng tính được {totals[key]}")
    return {"currency": "VND", "items": lines, "totals": totals, "differences": flags}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="Tệp JSON chứa items và declared nếu có")
    args = parser.parse_args()
    try:
        payload = json.loads(args.data.read_text(encoding="utf-8-sig"), parse_float=Decimal)
        result = calculate(payload)
    except (OSError, ValueError, InvalidOperation) as exc:
        print(f"Lỗi dữ liệu: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["differences"] else 0


if __name__ == "__main__":
    sys.exit(main())
