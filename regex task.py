# import re
#Q1.Find all words starting with s,p or r and ends at 'at
s="sat mat pat cat rat bat"
import re
r=re.findall(r'[spr]at',s)
print(r)

#Q2.Find all words starting with except s,p or r and ends at 'at'
s="sat mat pat cat rat bat"
import re
r=re.findall(r'\b[^][spr]at\b',s)
print(r)
#Q3.Find all 3,4 and 5 digit numbers from the string
s="123 6738 34556 355666 76767564 445222"
import re
r=re.findall(r'\b[0-9]{3,5}\b',s)
print(r)
#Q4.Find all 3,4 and 5 letter words from the string
z="The quick brown fox jumps over the lazy dog"
import re
r=re.findall(r'\b[a-z]{3,5}\b',z)
print(r)
#Q5.Write a program to find filenames with particular extension
s="s.html,k.txt,m.jpeg,l.py,a.jpeg"
import re
m=re.findall(r'[a-z]+[.]txt',s)
print(m)
#Q6.Write a program to find words containing 'z' from a string
import re
s = "abcdz abzcd zabcd hjklj"
result = re.findall(r'\b\w*z\w*\b', s)
print(result)
#Q7.Check whether the given string contains only lowercase, uppercase,digits and underscore
s="fghjkljhj6789087689_6"
import re
m=re.search(r'^[A-Za-z0-9_]+$', s)
if(m):
    print("Valid")
    print(m.group())
else:
    print("Invalid")

#Q8.Write a program to extract year/month/date from a url
s="www.washingtonpost.com/news/football-insider/wp/2016/09/02"
import re
m=re.search(r'[0-9]{4}/[0-9]{2}/[0-9]{2}',s)
if(m):
    print("found")
    print(m.group())
else:
    print("not found")
# #Q9.Replace \n with space
s = """Keep the blue flag
flying high
Chelsea"""
import re
result = re.sub('\n', ' ',s)
print(result)
#output:Keep the blue flag flying high Chelsea
#
#Q10.Replace dot,comma and space  with :
#
s="Python is a,Programming language."
import re
m=re.sub(r'[. ,]',':',s)
print(m)
# output:"Python:is:a:Programming:language:"
#Q11.Remove all alphanumeric characters from the string
s="adfsgdhvj5678 &#%%^&& sfdhfhj _RfGGGG"
import re
m=re.sub(r'[a-zA-Z0-9]+',"",s)
print(m)
#output:" &#%%^&&  _"
#Q12.Find all words starting with vowel and ends with vowel from the given string
s="red green orange"
import re
m=re.findall(r'[aeiou][a-z]+[aeiou]',s)
print(m)

#Q13.Find the count of numbers in the string
s="One 1 two 2 three 3 four 4456787"
import re
r=re.findall(r'\d',s)
print(len(r))