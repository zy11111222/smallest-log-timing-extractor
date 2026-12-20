import re,sys
open(sys.argv[2],'w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(sys.argv[1]).read())))))
