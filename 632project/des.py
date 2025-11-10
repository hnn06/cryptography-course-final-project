pc1_box=[57,49,41,33,25,17,9,1,58,50,42,34,26,18,10,2,59,51,43,35,27,19,11,3,60,62,44,36,63,55,47,39,31,23,15,7,62,54,46,38,30,22,14,6,61,53,45,37,29,21,13,5,28,20,12,4]
input_key=[0,0,0,0,1,1,1,1,0,0,0,1,0,1,0,1,0,1,1,1,0,0,0,1,1,1,0,0,1,0,0,1,0,1,0,0,0,1,1,1,1,1,0,1,1,0,0,1,1,1,1,0,1,0,0,0,0,1,0,1,1,0,0,1]
pc2_box=[14,17,11,24,1,5,3,28,15,6,21,10,23,19,12,4,26,8,16,7,27,20,13,2,41,52,31,37,47,55,30,40,51,45,33,48,44,49,39,56,34,53,46,42,50,36,29,32]

def pc1(pc1_box,input_key):
    key_pc1=[]
    for i in pc1_box:
        key_pc1.append(input_key[i-1])
    #print(key_pc1)    
    return key_pc1    

def LCS(key_pc1,i):
    key_left=key_pc1[:28]
    key_right=key_pc1[28:]
    key_left_shifted= key_left[i:]+key_left[:i]
    key_right_shifted= key_right[i:]+key_right[:i]
    shifted_key=key_left_shifted+key_right_shifted
    return shifted_key
    
def pc2(pc2_box,shifted_key):
    key=[]
    for i in pc2_box:
        key.append(shifted_key[i-1])
    print(key)    
    return key  

for i in range(1,16):
    pc2(pc2_box,LCS(pc1(pc1_box,input_key),i))