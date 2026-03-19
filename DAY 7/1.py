#Roy wants to change his profile
#icture on Facebook. Now Facebook has some restriction
#over the dimension of picture that we can upload.
#Minimum dimension of the picture can be L x L, where 
#L is the length of the side of square.

L=int(input())
N=int(input())
for x in range(N):
   W,H=map(int,input().split())
   if W<L or H<L:
        print("UPLOAD ANOTHER")
   elif W==H:
        print("ACCEPTED")
   else:
        print("CROP IT") 