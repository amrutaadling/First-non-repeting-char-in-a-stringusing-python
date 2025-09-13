def repeat_char(s):
    for i in range(len(s)):
        repeat = False
        for j in range(len(s)):
            if s[i]==s[j] and i != j:
                repeat =True
                break
        if repeat == False:
            return s[i]
        
    return -1
s="abcabc"
ans=repeat_char(s)
if ans==-1:
    print("All char are repeted")
else:
    print(repeat_char(s))