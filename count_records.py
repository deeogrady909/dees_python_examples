data = """
.OTC.AAA Type: TRADE Status OK
	MdMsgType	|	15
	wPartId	|	C
	wSeqNum	|	1
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	46.12
	wPlAction	|	A
	wPlSide	|	A
	wPlSize	|	780
.OTC.AAB Type: TRADE Status OK
	MdMsgType	|	1
	wPartId	|	D
	wSeqNum	|	2
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	30.88
	wPlAction	|	C
	wPlSide	|	A
	wPlSize	|	265
.OTC.AAC Type: TRADE Status OK
	MdMsgType	|	15
	wPartId	|	A
	wSeqNum	|	3
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	35.85
	wPlAction	|	A
	wPlSide	|	A
	wPlSize	|	380
.OTC.AAD Type: TRADE Status OK
	MdMsgType	|	15
	wPartId	|	A
	wSeqNum	|	4
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	19.3
	wPlAction	|	D
	wPlSide	|	A
	wPlSize	|	250
.OTC.AAE Type: TRADE Status OK
	MdMsgType	|	13
	wPartId	|	D
	wSeqNum	|	5
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	60.95
	wPlAction	|	C
	wPlSide	|	B
	wPlSize	|	270
.OTC.AAF Type: TRADE Status OK
	MdMsgType	|	13
	wPartId	|	B
	wSeqNum	|	6
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	53.49
	wPlAction	|	D
	wPlSide	|	B
	wPlSize	|	70
.OTC.AAG Type: TRADE Status OK
	MdMsgType	|	7
	wPartId	|	C
	wSeqNum	|	7
	wSrcTime	|	Tue Feb  3 12:53:22 2015
	wPlPrice	|	69.8
	wPlAction	|	A
	wPlSide	|	A
	wPlSize	|	850
""" 


# Split by record headers
records = data.strip().split('.OTC.')

print(records)

record_count = 0
c_action_count = 0
rec_array = []

for rec in records:
    if not rec.strip():
        continue
    record_count += 1
    if "wPlAction\t|\tC" in rec:
        rec_array.append(rec)
        c_action_count += 1

print(f"Total records: {record_count}")
print(f"Records with wPlAction = C: {c_action_count}")
for i in rec_array:
    print(i)
