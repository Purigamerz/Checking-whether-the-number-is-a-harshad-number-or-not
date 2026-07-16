#!/usr/bin/env python
# coding: utf-8

# In[3]:


try:
    a=int(input("Enter a valid integer which is to be checked"))
    b=a
    s=0
    while(b>0):
        s=s+(b%10)
        b=int(b/10)
    if(a%s==0):
        print("The number is a harshad number")
    else:
        print("The number isn't a harshad number")
except ValueError:
    print("Enter a valid integer ")


# In[ ]:




