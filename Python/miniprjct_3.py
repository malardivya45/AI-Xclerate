results = {"Asha": [88, 92, 79], "Ravi": [45, 60, 52], "Kiran": [35, 48, 41], "Meena": [95, 89, 97], "Arun": [70, 66, 58]}
topper_name=""
passco=0
ttl=0
for nm,mrk in results.items():
    name=nmispyh
    total=sum(mrk)
    pd=all(m>=50 for m in mrk)
    status="Passsed" if pd else "Failed"
    if pd:
        passco+=1
    if total>ttl:
        ttl=total
        topper_name=name
    print(f"Student name:{name}\nTotal marks:{total}\nAverage:{(sum(mrk)/len(mrk))}")
print(f"CLass topper:{topper_name} Pass percenatge is{(passco/len(results))*100:.2f}%")


