import csv
from decimal import Decimal
with open("practice-data (1).csv","r") as file:
    data=csv.DictReader(file)
    with open("output.csv","w",newline="") as output_file:
        fields = ["invoice_id", "date", "customer_code",
          "quantity", "unit_price", "tax_rate", "total"]
        writer=csv.DictWriter(output_file,fieldnames=fields)
        writer.writeheader()
        with open("error_log.txt","w",newline="") as error_log_file:
            for row in data:
                try:
                    quantity=int(row["quantity"])
                    if quantity <= 0:
                       error_log_file.write(f"{row['invoice_id']} - invalid quantity: {quantity}\n")
                       print("invalid quantity")
                    else:
                        unit_price=Decimal(row["unit_price"])
                        tax_rate=Decimal(row["tax_rate"])
                        subtotal=quantity*unit_price
                        tax=subtotal*tax_rate/100
                        total=subtotal+tax
                        total=total.quantize(Decimal("0.01"))
                        print(total)
                        writer.writerow({
                            "invoice_id": row["invoice_id"],
                            "date": row["date"],
                            "customer_code":row["customer_code"],
                            "quantity":quantity,
                            "unit_price":unit_price,
                            "tax_rate":tax_rate,
                            "total": total
                
                        })
                except ValueError:
                    error_log_file.write(f"{row['invoice_id']} - invalid quantity format\n")
                    continue