def Tag_generation(k,x):
	CBC_out_first=CBC_output_list[0]
	#print(CBC_out_first)
	for x in CBC_out_first[0]:
		print(x)
	CBC_out_first=[ hex(int(x))[2:].upper().zfill(2)  for x in CBC_out_first[0]] #transforms CBC output list from decimal to hex to input it to AES_CBC
	AES_Encryption(CBC_out_first)
	tag_list=[]
	
	###xor CBC_ouyput[-1] with k1 or k2
	
	##transform k into hex first then to int 
	k_hex= [''.join(k[i:i+8]) for i in range(0, len(k), 8)]
	k_int= [int(hex_string, 16) for hex_string in k_hex]
	CBC_out_last=CBC_output_list[-1]
	CBC_last_xored=[]

	for x, y in zip(CBC_out_last,k_int):
		CBC_last_xored.append(xor(x,y))
		
	for x, y in zip(CBC_output_list[0],CBC_last_xored):
		#print(x,y)
		for i,j in zip(x,y):
		#print(x,y)
			result=xor(int(i),int(j)) 
			tag_list.append(result)
	#result=xor(CBC_output_list[0],CBC_output_list[-1])
	return tag_list


def generate_counters(seed):
    # Set the seed for the random number generator
    random.seed(seed)
    # Generate random bytes
    random_bytes = bytes([random.randint(0, 255) for _ in range(16)])  # Generate 16 random bytes
    # Convert random bytes to counters
    return [format(x, '02x') for x in random_bytes]

# Example usage:
# Set a seed (this should be the same for both users)
seed = 123456

# Generate counters using the seed
counters = generate_counters(seed)
print("counter=",counters)


def block_list_generation(nonce,plainText):
	P=nonce+plainText
	blocks_list=[] #list of blocks in hex format 
	padded=False# this will be used for choosing between k1 and k2 later
	for i in range(0, len(P), 16): #joining nonce with plain text
		blocks_list.append(P[i:i+16])
	#print("blocks list=",blocks_list)
	if len(blocks_list[-1])<16: #checking last block size to pad if less than 128
		padded=True # this will be used for choosing between k1 and k2 later
		for i in range(16-len(blocks_list[-1])):
			blocks_list[-1].append(0)	
	return blocks_list

blocks_list=block_list_generation(nonce,plainText)
