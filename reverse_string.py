#The below saves the string elements into result variable.
#The result variable concatenate its last item added with the next i(next letter in text)
#For example if last letter added was h the next time when it will add result = i + result it will add result = "e" + "h" making result = eh
def reverse(text):
  result =""
  for i in text:
    result = i + result
  return result

print(reverse("Iqra"))

#And the above code explaination is the reason we cant do the below:
def reverse(text):
  result =""
  for i in text:
    result = result + i
  return result


print(reverse("Iqra"))