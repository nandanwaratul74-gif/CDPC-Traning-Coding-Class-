# Take input string S
# Create an empty result string
# Traverse each character in the string
# If character is lowercase, convert it to uppercase
# If character is uppercase, convert it to lowercase
# Append converted character to result
# After processing all characters, print the final result
  
s=input()
ans=""
for x in s:
    if x.islower():
        ans+=x.upper()
    elif x.isupper():
        ans+=x.lower()