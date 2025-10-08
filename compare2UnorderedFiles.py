def parse_records_to_dict(file_path):
    with open(file_path, 'r') as f:
        content = f.read()
    
    records = content.strip().split('.OTC.')
    parsed = {}
    
    for rec in records:
        rec = rec.strip()
        if not rec:
            continue
        lines = rec.splitlines()
        header = lines[0].strip()
        record_id = header.split()[0]  # e.g. 'AAA'
        full_id = f'.OTC.{record_id}'  # e.g. '.OTC.AAA'
        fields = {}
        for line in lines[1:]:
            if '|' in line:
                key, value = [part.strip() for part in line.split('|', 1)]
                fields[key] = value
        parsed[full_id] = fields
    
    return parsed

def compare_unordered_files(file1, file2):
    recs1 = parse_records_to_dict(file1)
    recs2 = parse_records_to_dict(file2)

    print(recs1)

    
    all_keys = set(recs1.keys()) | set(recs2.keys())
    identical = True

    for key in sorted(all_keys):
        r1 = recs1.get(key)
        r2 = recs2.get(key)

        print(r1)

        if r1 is None:
            print(f"\n📄 Record {key} is missing in {file1}")
            identical = False
        elif r2 is None:
            print(f"\n📄 Record {key} is missing in {file2}")
            identical = False
        else:
            # Compare fields
            all_fields = set(r1.keys()) | set(r2.keys())
            for field in all_fields:
                v1 = r1.get(field, '<missing>')
                v2 = r2.get(field, '<missing>')
                if v1 != v2:
                    print(f"\n🔍 Difference in record {key}, field '{field}':")
                    print(f"  {file1}: {v1}")
                    print(f"  {file2}: {v2}")
                    identical = False

    if identical:
        print("✅ The files are identical (record-wise, unordered).")
    else:
        print("\n❌ Differences found between the files.")

# Example usage:
compare_unordered_files("file1", "file2")
