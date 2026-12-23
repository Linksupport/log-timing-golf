import re,os
p=os.listdir('/input')[0]
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+p).read()))),file=open('/output/'+p[:-2]+'out','w'))
