#fasta format reading
from Bio import SeqIO
def read_fasta(file_path,fmt="fasta"):
    recs=list(SeqIO.parse(file_path,fmt))
    return recs



