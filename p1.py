# user_name = "ahmad salah"
# newstr = ""
# arr = user_name.split(" ")
# for x in arr:
#     newstr += x[0].upper()
# print(newstr)




user_name = "ahmad salah"
newstr = ""
arr = user_name.split(" ")
for x in arr:
    newstr+=  x[0].upper() + x[1:] + ' '

print(newstr.strip())




# print(str.upper())
# print(str.lower())
# print(str[11:])

# if 'tu' not in str:
#     print('found')
# else:
#     print('not found')


# print(len(str))

# print(str[len(str)-1])
# for x in str:
#     print(x)
# print('good')
