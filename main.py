import re,sys;a=sys.argv
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(a[1]).read()))),file=open(a[2],'w'))
