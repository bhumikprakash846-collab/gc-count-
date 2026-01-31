#percentage of gc in a sequence
from fastaread import read_fasta
def gc_cnt(f):
    recs=read_fasta(f)
    D_max=0
    d_id=None
    for rec in recs:
        gc_content=100*float(rec.seq.count("G") + rec.seq.count("C"))/len(rec.seq)
        if gc_content>D_max:
            D_max=gc_content
            d_id=rec.id
    print(d_id,D_max)
f=input("enter file path:")
gc_cnt(f)
