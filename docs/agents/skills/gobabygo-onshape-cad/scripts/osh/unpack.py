# Lane 13 (from l12): any "<element> - " prefix stripped. Lane 12: unpack an Onshape STL export zip (sent to the loopback sink) into <out dir>, one STL per part, names as lane 10/11:
# no 'Part Studio 1 - ' prefix, 'Ø' restored (the zip stores names as cp437). usage: python3 l12/unpack.py <zip> <out dir>
import zipfile, sys, os
z = zipfile.ZipFile(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True); n = 0
for i in z.infolist():
    name = i.filename
    if not (i.flag_bits & 0x800):
        try: name = name.encode('cp437').decode('utf-8')
        except UnicodeError: pass
    name = os.path.basename(name).rsplit(" - ", 1)[-1]
    open(os.path.join(out, name), 'wb').write(z.read(i)); n += 1
print(n, 'files ->', out)
