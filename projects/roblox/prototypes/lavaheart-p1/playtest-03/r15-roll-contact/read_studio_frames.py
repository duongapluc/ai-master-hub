"""Read the two Studio client captures. Validate the four roll tracks on each rig."""
import base64
import csv
import re
import struct
import sys
from pathlib import Path

DIRS=("Forward","Backward","Left","Right")
GROUPS=("foot","hip","back","shoulder","hand","head","other")
source=Path(sys.argv[1]).read_text(encoding="utf-8-sig")
target=Path(sys.argv[2])
packets={}
for client,rig,direction,block,payload in re.findall(r"\[ROLLFRAME\] C([12]) (Phase|Anchor) ([1-4]) ([12]) ([A-Za-z0-9+/=]+)",source):
    key=(client,rig,int(direction))
    slots=packets.setdefault(key,{})
    assert int(block) not in slots and len(payload)==768, f"invalid log packet: {key}, {block}"
    slots[int(block)]=payload
assert len(packets)==16,f"expected 16 client/rig/direction tracks, got {len(packets)}"
keyed={}
for key,slots in packets.items():
    assert set(slots)=={1,2},f"missing packet: {key}"
    data=base64.b64decode(slots[1]+slots[2],validate=True)
    assert len(data)==144*8,f"incomplete client payload: {key}"
    keyed[key]=list(struct.iter_unpack("<hhhBB",data))

all_gaps=[]
heads=[]
with target.open("x",encoding="utf-8",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(("client","rig","direction","frame_zero_based","source_seconds",
        "gap_studs","head_gap_studs","hip_gap_studs","closest_support","near_support"))
    for (client,rig,direction),rows in sorted(keyed.items()):
        g=[row[0] for row in rows]
        h=[row[1] for row in rows]
        all_gaps.extend(g)
        heads.extend(h)
        mask=0
        for seq,(gap,head,hip,key,groups) in enumerate(rows):
            assert 1<=key<=len(GROUPS)
            mask|=groups
            names=[a for i,a in enumerate(GROUPS) if groups & (1<<i)]
            writer.writerow(("C"+client,rig,DIRS[direction-1],seq,f"{seq/60:.5f}",
                f"{gap/1000:.3f}",f"{head/1000:.3f}",f"{hip/1000:.3f}",GROUPS[key-1],"|".join(names)))
        assert min(g)>=-45 and max(g)<=75 and min(h)>=15 and mask&15==15, (client,rig,direction)
        print(f"C{client} {rig} {DIRS[direction-1]} | 144 frames | gap {min(g)/1000:.3f}..{max(g)/1000:.3f}"
              f" | head >= {min(h)/1000:.3f} | hip <= {min(x[2] for x in rows)/1000:.3f}")
print(f"2304 frames from two clients | gap {min(all_gaps)/1000:.3f}..{max(all_gaps)/1000:.3f}"
      f" | head >= {min(heads)/1000:.3f}")
