import sys
import math
maximum=-math.inf
minimum=math.inf
rn= 0
col_no =0
row_c =0
r_n=0
cn=0
for row in sys.stdin:
    row_c=row_c +1
    col_c=0
    column =row.strip().split("\t")

    for num in column:
         col_c=col_c + 1
         num= float(num)
         if num>maximum:
              maximum=num
              rn = row_c
              col_no =col_c
         if num<minimum:
            minimum=num
            r_n=row_c
            cn=col_c

print (f"the max is{maximum} ; the row id is {rn} ; column id is {col_no}")

print (f"the min is {minimum}; the row id is {r_n} ; the column id is {cn}")


