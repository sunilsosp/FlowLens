import argparse, collections, csv, ipaddress, json
from pathlib import Path
def summarize(rows,limit=5):
    talkers=collections.Counter(); ports=collections.Counter(); total=0; invalid=0
    for row in rows:
        try:
            src=str(ipaddress.ip_address(row["src_ip"])); ipaddress.ip_address(row["dst_ip"])
            port=int(row["dst_port"]); size=int(row["bytes"])
            if not 0<=port<=65535 or size<0: raise ValueError()
        except (KeyError,ValueError,TypeError): invalid+=1; continue
        talkers[src]+=size; ports[port]+=1; total+=size
    return {"total_bytes":total,"top_sources_by_bytes":talkers.most_common(limit),"top_destination_ports":ports.most_common(limit),"invalid_rows":invalid}
def main():
    p=argparse.ArgumentParser(); p.add_argument("flows",type=Path); p.add_argument("--limit",type=int,default=5); a=p.parse_args()
    if a.limit<1: p.error("limit must be positive")
    with a.flows.open(newline="",encoding="utf-8") as f: print(json.dumps(summarize(csv.DictReader(f),a.limit),indent=2))
if __name__=="__main__": main()
