def process_data(data):
    res = []
    for d in data:
        val = d * 1.15
        s = f"Total: {val:.2f}"
        print(s)
        res.append(val)
    with open("log.txt", "a") as f:
        f.write(str(res) + "\n")
    return res
def calculate_with_tax(value, tax_rate=0.15):
    return value * (1 + tax_rate)

def format_total(value):
    return f"Total: {value:.2f}"

def append_to_log(results, filename="log.txt"):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(str(results) + "\n")

def process_data(data, tax_rate=0.15, log_file="log.txt", verbose=True):
    totals = [calculate_with_tax(d, tax_rate) for d in data]

    if verbose:
        for total in totals:
            print(format_total(total))

    append_to_log(totals, filename=log_file)

    return totals