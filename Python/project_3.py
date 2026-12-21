# #exercise 1
# a=input()
# a=a.replace(" ","").lower()
# if a[::]==a[::-1]:
#     print("Pallindrome")
# else:
#     print("Not pallindrome")

# #exercise 2
# sen=input()
# letter=list(sen)
# vowel="aeiou"
# c=0
# for i in letter:
#     if i in vowel:
#         c+=1
# print("vowels count",c)

# #exercise 3
# mail="asha.k@bitsathy.ac.in"
# val=mail.find("@")
# print(f"Username:{mail[:val]} \n Domain: {mail[val+1:]}")

# #exercise 4
# marks=[56,78,91,45,67,88,39,72]
# count=0
# for i in range(len(marks)):
#     if i>=50:
#         count+=1
# print(f"Highest mark:{max(marks)}\nLowest mark:{min(marks)}\nAverage:{sum(marks)/len(marks):.2f}")
    
# #exercise 5
# roll=[105,101,103,101,108,105,110]
# dup=[]
# for i in roll:
#     if i not in dup:
#         dup.append(i)
# print(dup)    

# #exercise 6
# even=[i for i in range(1,21) if i%2==0]
# odd=[i for i in range(1,21) if i%2!=0]
# print(even,"\n",odd)

# #exercise 7
# friend={
#     "Malar":"0987654321",
#     "Swathi" : "12324567890",
#     "Madhu" : "6879054321",
#     "SWERTH" : "9087654321"
# }
# print(friend.get("Malar"))
# print(friend.get("wer"))

# #exercise 8
# wrd="this is the black panther"
# wrd=wrd.lower().strip().split(" ")
# freq={}
# for i in wrd:
#     freq[i]=freq.get(i,0)+1
# print(freq)

# #exercise 9
# a = {"Python", "AI", "Drones", "Robotics"}
# b = {"AI", "IoT", "Python", "Design"}
# print(f"Shared:{a&b}\nEither:{a|b}\nA only{a-b}")

#exercise 10
spam={"win", "free", "prize", "click", "offer", "lottery"}
spminp=input()
spm=spminp.lower().strip().split()
c=0
for i in spm:
    if i in spam:c+=1
if c>=2:
    print("Spam")
else:
    print("Not spam")