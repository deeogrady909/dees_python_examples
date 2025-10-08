def parse_records(file_path):
    with open(file_path, 'r') as f:
        content = f.read()
    records = content.strip().split('.OTC.')
    parsed = []
    for rec in records:
        rec = rec.strip()
        if not rec:
            continue
        lines = rec.splitlines()
        header = lines[0].strip()
        fields = {}
        for line in lines[1:]:
            if '|' in line:
                key, value = [part.strip() for part in line.split('|', 1)]
                fields[key] = value
        parsed.append((header, fields))
        print(parsed)
        print(len(parsed))
    return parsed

def compare_files(file1, file2):
    recs1 = parse_records(file1)
    recs2 = parse_records(file2)

    identical = True
    max_len = max(len(recs1), len(recs2))

    for i in range(max_len):
        if i >= len(recs1):
            print(f"\nRecord {i + 1} exists in {file2} but not in {file1}")
            identical = False
            continue
        if i >= len(recs2):
            print(f"\nRecord {i + 1} exists in {file1} but not in {file2}")
            identical = False
            continue
#        print("------printing recs here-----------")
#        print(recs1[i])
        header1, fields1 = recs1[i]
        header2, fields2 = recs2[i]

        if header1 != header2:
            print(f"\nRecord {i + 1} header mismatch:")
            print(f"  {file1}: {header1}")
            print(f"  {file2}: {header2}")
            identical = False

        all_keys = set(fields1.keys()) | set(fields2.keys())

#        print("----------printing sets here------------------------------")
#        print(set(fields1.keys()))
#        print(all_keys)
#        print("----------------------------------------")

        for key in all_keys:
            val1 = fields1.get(key, '<missing>')
            val2 = fields2.get(key, '<missing>')
            if val1 != val2:
                print(f"\nRecord {i + 1} field '{key}' differs:")
                print(f"  {file1}: {val1}")
                print(f"  {file2}: {val2}")
                identical = False

    if identical:
        print("✅ The files are identical.")
    else:
        print("\n❌ Differences found between the files.")




compare_files("file1", "file2")
