import hashlib
from logging import raiseExceptions
import math
import random
import numpy as np
from operator import xor
from Polynomail_multiplication_128 import arithmetic_on_polynomials_in_𝐺𝐹128

def hex2bin(hex_str):
	#####This function transforms any hexadecimal value into binary of 8 bits, for example hex2bin('6f')='01101111'
	res = "{0:08b}".format(int(hex_str, 16))
	return res
   

def int2bin(integer):
	#######This function transforms any decimal value into a binary of 8 bits, for example, for example int2bin(10)='00001010'
	res="{0:08b}".format(int(integer))
	return res

 
def initialization():
	####This function defines the Rcon and the Substitution box (Sbox-> 256 elements) and the inverse one (InvSbox-> 256 elements)
	Rcon=['8d','01','02','04','08','10','20','40','80','1b','36']
	Sbox=['63', '7c', '77', '7b', 'f2', '6b', '6f', 'c5', '30', '01', '67', '2b', 'fe', 'd7', 'ab', '76', 'ca','82', 'c9', '7d', 'fa', '59', '47', 'f0', 'ad', 'd4', 'a2', 'af', '9c', 'a4', '72','c0','b7', 'fd', '93', '26', '36', '3f', 'f7', 'cc', '34', 'a5', 'e5', 'f1', '71', 'd8', '31', '15', '04', 'c7', '23', 'c3', '18', '96', '05', '9a', '07', '12', '80', 'e2', 'eb', '27', 'b2', '75','09', '83', '2c', '1a', '1b', '6e', '5a', 'a0', '52', '3b', 'd6', 'b3', '29', 'e3', '2f', '84', '53', 'd1', '00', 'ed', '20', 'fc', 'b1', '5b', '6a', 'cb', 'be', '39', '4a', '4c', '58', 'cf', 'd0', 'ef', 'aa', 'fb', '43', '4d', '33', '85', '45', 'f9', '02', '7f', '50', '3c', '9f', 'a8', '51', 'a3', '40', '8f', '92', '9d', '38', 'f5', 'bc', 'b6', 'da', '21', '10', 'ff', 'f3', 'd2', 'cd', '0c','13', 'ec', '5f', '97', '44', '17', 'c4',  'a7', '7e',  '3d', '64', '5d', '19', '73',  '60', '81', '4f', 'dc', '22', '2a', '90', '88', '46', 'ee', 'b8', '14', 'de', '5e', '0b', 'db', 'e0', '32','3a','0a', '49', '06', '24', '5c', 'c2', 'd3', 'ac', '62', '91', '95', 'e4', '79', 'e7', 'c8', '37', '6d','8d', 'd5', '4e', 'a9', '6c', '56', 'f4', 'ea', '65', '7a', 'ae', '08', 'ba', '78', '25','2e', '1c', 'a6', 'b4', 'c6', 'e8', 'dd', '74', '1f', '4b' ,'bd', '8b', '8a', '70', '3e', 'b5', '66', '48', '03', 'f6', '0e','61', '35', '57', 'b9', '86', 'c1', '1d', '9e', 'e1', 'f8', '98', '11','69', 'd9','8e', '94', '9b', '1e', '87', 'e9','ce', '55', '28', 'df', '8c', 'a1', '89', '0d', 'bf', 'e6', '42', '68', '41', '99', '2d', '0f', 'b0', '54', 'bb', '16']
	InvSbox=['52', '09', '6a', 'd5', '30', '36', 'a5', '38', 'bf', '40', 'a3', '9e','81', 'f3', 'd7', 'fb', '7c', 'e3', '39', '82', '9b', '2f', 'ff', '87', '34', '8e','43', '44', 'c4', 'de', 'e9', 'cb', '54', '7b', '94', '32', 'a6', 'c2', '23', '3d', 'ee', '4c', '95', '0b', '42', 'fa', 'c3', '4e', '08', '2e', 'a1', '66', '28', 'd9', '24','b2', '76', '5b', 'a2', '49', '6d', '8b', 'd1', '25', '72', 'f8', 'f6', '64', '86', '68', '98', '16', 'd4', 'a4', '5c', 'cc', '5d', '65', 'b6', '92', '6c', '70', '48', '50', 'fd', 'ed', 'b9', 'da', '5e', '15', '46', '57', 'a7', '8d', '9d', '84', '90', 'd8', 'ab', '00', '8c', 'bc', 'd3', '0a', 'f7','e4', '58', '05', 'b8', 'b3', '45', '06', 'd0', '2c', '1e', '8f', 'ca', '3f', '0f', '02', 'c1', 'af', 'bd','03', '01', '13', '8a','6b', '3a', '91', '11', '41', '4f', '67', 'dc', 'ea', '97', 'f2', 'cf','ce', 'f0', 'b4', 'e6', '73', '96', 'ac', '74', '22', 'e7', 'ad', '35', '85', 'e2', 'f9', '37', 'e8', '1c', '75', 'df', '6e', '47', 'f1', '1a', '71', '1d', '29', 'c5', '89', '6f', 'b7', '62', '0e', 'aa', '18', 'be', '1b','fc', '56','3e', '4b', 'c6', 'd2', '79', '20', '9a', 'db', 'c0', 'fe', '78', 'cd', '5a', 'f4', '1f', 'dd', 'a8', '33', '88', '07', 'c7', '31', 'b1', '12','10', '59', '27','80', 'ec', '5f', '60', '51', '7f', 'a9', '19', 'b5', '4a', '0d', '2d', 'e5', '7a', '9f', '93', 'c9', '9c', 'ef',  'a0', 'e0','3b', '4d', 'ae', '2a', 'f5', 'b0', 'c8', 'eb', 'bb', '3c', '83', '53', '99', '61', '17', '2b', '04', '7e', 'ba', '77', 'd6', '26', 'e1', '69', '14', '63', '55', '21', '0c', '7d']
	return Rcon, Sbox, InvSbox
  
Rcon, Sbox, InvSbox = initialization()

def Rotate_Vector_Left(Word):
	#####This function performs a one-byte circular shift to the left, used during the shift rows operation related to the Encryption Procedure
	###Word is a a matrix of dimension 1x4
	nrow,ncol = Word.shape
	#print(nrow,ncol)
	Word_Rotate_Left=np.zeros((nrow,ncol))
	#print(Word_Rotate_Left)
	Word_Rotate_Left[0,ncol-1]=Word[0,0]
	#print(Word_Rotate_Left)
	Word_Rotate_Left[0,0:ncol-1]=Word[0,1:ncol]
	#print(Word_Rotate_Left)
	return Word_Rotate_Left

#print(Rotate_Vector_Left(Word))

def Rotate_Vector_Right(Word):
	#####This function performs a one-byte circular shift to the left, used during the inverse shift rows operation related to the Decryption Procedure
	###Word is a a matrix of dimension 1x4
    nrow,ncol = Word.shape
    Word_Rotate_Right=np.zeros((nrow,ncol))
    Word_Rotate_Right[0,0]=Word[0,ncol-1]
    Word_Rotate_Right[0,1:ncol]=Word[0,0:ncol-1]
    return Word_Rotate_Right
#print(Rotate_Vector_Right(Word))

def Sub_Bytes(Word,Sbox):
			#######Sub_Bytes is a function that substitutes a row matrix based on Sbox, used during Substitute Byte Operation related to the Encryption Procedure
			if isinstance(Word, np.ndarray) and isinstance(Word[0], np.ndarray):
				ncol = len(Word[0])
			else:
				ncol = len(Word)
			Word_Sub_Bytes=np.zeros((1,ncol))
			for tt in range(0, ncol):
				test=Word[tt]
				test_binary=int2bin(test)
				test_left=test_binary[0]+test_binary[1]+test_binary[2]+test_binary[3]
				test_right=test_binary[4]+test_binary[5]+test_binary[6]+test_binary[7]
				test_hex=Sbox[16*int(test_left,2)+int(test_right,2)]
				Word_Sub_Bytes[0,tt]=int(test_hex,16)
				#print("wordsubbytes=",Word_Sub_Bytes[0,tt])	
			return Word_Sub_Bytes
#print(Sub_Bytes(Word,Sbox))

def Inv_Sub_Bytes(Word, InvSbox):
            #######Sub_Bytes is a function that substitutes a row matrix based on InvSbox used during the inverse Substitute Byte Operation related to the Decryption Procedure
            if isinstance(Word, np.ndarray) and isinstance(Word[0], np.ndarray):
                ncol = len(Word[0])
            else:
                ncol = len(Word)
            Word_Inv_Sub_Bytes=np.zeros((1,ncol))
            for tt in range(0, ncol):
                test=Word[tt]
                test_binary=int2bin(test)
                test_left=test_binary[0]+test_binary[1]+test_binary[2]+test_binary[3]
                test_right=test_binary[4]+test_binary[5]+test_binary[6]+test_binary[7]
                test_hex=InvSbox[16*int(test_left,2)+int(test_right,2)]
                Word_Inv_Sub_Bytes[0,tt]=int(test_hex,16)
            return Word_Inv_Sub_Bytes
#print(Inv_Sub_Bytes(Word, InvSbox))

def Complex_Function(Word,i, Rcon):
	####The Complex Function (g) used during the Key Expansion Procedure 
	[Rcon, Sbox, InvSbox]=initialization()
	#####Word is matrix of dimension [4x1]
	Word_Reshape=np.reshape(Word,(1,4))
	Word_Rotate=Rotate_Vector_Left(Word_Reshape)
	#print("word rotate=",Word_Rotate)
	Word_Sub=Sub_Bytes(Word_Rotate[0],Sbox)
	Rcon_Para=str(Rcon[i])
	Word_Sub[0,0]=xor(int(Word_Sub[0,0]), int(Rcon_Para,16))
	return np.reshape(Word_Sub,(4,1))
#print(Complex_Function(Word,1, Rcon))

def Add_Round_Key(Key,Word):
	####The Add Round Key Operation used for both Encryption and Decryption Procedures
	nrow, ncol = Word.shape
	Word_Round_Key=np.zeros((4,4))
	for kk in range(0,ncol):
		for ss in range(0,nrow):
			Word_Round_Key[ss,kk]=xor(int(Word[ss,kk]),int(Key[ss,kk]))
	return Word_Round_Key


def Sbox_Operation(Word, Sbox):
	####The Substitute Byte Operation related to the Encryption Procedure
	nrow, ncol = Word.shape
	Word_Sbox=np.zeros((4,4))
	for kk in range(0,nrow):
		#print("word at kk",Word[kk])
		Word_Sbox[kk]=Sub_Bytes(Word[kk],Sbox)
	return Word_Sbox
#print(Sbox_Operation(Word, Sbox))

def Shift_Rows(Word):
	####The Shift Rows operation related to the Encryption Procedure
	nrow, ncol = Word.shape
	Word_Shift_Rows=np.zeros((nrow,ncol))
	Word_Shift_Rows[0]=Word[0]  #vector
	#print("wsr",Word_Shift_Rows)
	for kk in range(1,nrow):
		test=Word[kk]
		
		test=test.reshape(1,-1)
		
		for ff in range(0,kk):
			s=Rotate_Vector_Left(test)

			Word_Shift_Rows[kk]=np.squeeze(s)
	
			test=Word_Shift_Rows[kk]
			test=test.reshape(1,-1)
	#Word_Shift_Rows=matrix(Word_Shift_Rows)
	return Word_Shift_Rows
#print(Shift_Rows(Word))	

def Inverse_Shift_Rows(Word):
        ####The Inverse Shift Rows operation related to the Encryption Procedure
        nrow, ncol = Word.shape
        Inverse_Word_Shift_Rows=np.zeros((nrow,ncol))
        Inverse_Word_Shift_Rows[0]=Word[0]
        for kk in range(1,nrow):
            test=Word[kk]
            test=test.reshape(1,-1)
            for ff in range(0,kk):
                s=Rotate_Vector_Right(test)
                Inverse_Word_Shift_Rows[kk]=np.squeeze(s)
                test=Inverse_Word_Shift_Rows[kk]
                test=test.reshape(1,-1)
        #Inverse_Word_Shift_Rows=matrix(Inverse_Word_Shift_Rows)
        return Inverse_Word_Shift_Rows
#print(Inverse_Shift_Rows(Word))

def Inv_Sbox_Operation(Word, InvSbox):
	###The inverse Substitute Byte Operation related to the Decryption Procedure
	nrow, ncol = Word.shape
	Inv_Word_Sbox=np.zeros((4,4))
	for kk in range(0,nrow):
		Inv_Word_Sbox[kk]=Inv_Sub_Bytes(Word[kk],InvSbox)
	
	return Inv_Word_Sbox
#print(Inv_Sbox_Operation(Word, InvSbox))

def galois_mult(a, b):
	####### This function presents the multiplication in GF(2^8), used during the Mix column Operation for both Encryption and Decryption
	p = 0
	hi_bit_set = 0
	for i in range(8):
		if (int(b) & 1 == 1): p = xor(p,int(a))
		hi_bit_set = int(a) & 0x80
		a =int(a)<< 1
		if hi_bit_set == 0x80: a=xor(int(a),0x1b)
		b=int(b) >>1
	return p % 256

def Mix_Column_Matrix_Pro(A,B):
	#####The Mix Column Operation for both Encryption and Decryption procedures
	nrow, ncol = A.shape
	Matrix_Product=np.zeros((nrow,ncol))
	Matrix_Product[0,0]=xor(xor(galois_mult(A[0,0],B[0,0]),galois_mult(A[0,1],B[1,0])),xor(galois_mult(A[0,2],B[2,0]),galois_mult(A[0,3],B[3,0])))
	Matrix_Product[0,1]=xor(xor(galois_mult(A[0,0],B[0,1]),galois_mult(A[0,1],B[1,1])),xor(galois_mult(A[0,2],B[2,1]),galois_mult(A[0,3],B[3,1])))
	Matrix_Product[0,2]=xor(xor(galois_mult(A[0,0],B[0,2]),galois_mult(A[0,1],B[1,2])),xor(galois_mult(A[0,2],B[2,2]),galois_mult(A[0,3],B[3,2])))
	Matrix_Product[0,3]=xor(xor(galois_mult(A[0,0],B[0,3]),galois_mult(A[0,1],B[1,3])),xor(galois_mult(A[0,2],B[2,3]),galois_mult(A[0,3],B[3,3])))
	Matrix_Product[1,0]=xor(xor(galois_mult(A[1,0],B[0,0]),galois_mult(A[1,1],B[1,0])),xor(galois_mult(A[1,2],B[2,0]),galois_mult(A[1,3],B[3,0])))
	Matrix_Product[1,1]=xor(xor(galois_mult(A[1,0],B[0,1]),galois_mult(A[1,1],B[1,1])),xor(galois_mult(A[1,2],B[2,1]),galois_mult(A[1,3],B[3,1])))
	Matrix_Product[1,2]=xor(xor(galois_mult(A[1,0],B[0,2]),galois_mult(A[1,1],B[1,2])),xor(galois_mult(A[1,2],B[2,2]),galois_mult(A[1,3],B[3,2])))
	Matrix_Product[1,3]=xor(xor(galois_mult(A[1,0],B[0,3]),galois_mult(A[1,1],B[1,3])),xor(galois_mult(A[1,2],B[2,3]),galois_mult(A[1,3],B[3,3])))
	Matrix_Product[2,0]=xor(xor(galois_mult(A[2,0],B[0,0]),galois_mult(A[2,1],B[1,0])),xor(galois_mult(A[2,2],B[2,0]),galois_mult(A[2,3],B[3,0])))
	Matrix_Product[2,1]=xor(xor(galois_mult(A[2,0],B[0,1]),galois_mult(A[2,1],B[1,1])),xor(galois_mult(A[2,2],B[2,1]),galois_mult(A[2,3],B[3,1])))
	Matrix_Product[2,2]=xor(xor(galois_mult(A[2,0],B[0,2]),galois_mult(A[2,1],B[1,2])),xor(galois_mult(A[2,2],B[2,2]),galois_mult(A[2,3],B[3,2])))
	Matrix_Product[2,3]=xor(xor(galois_mult(A[2,0],B[0,3]),galois_mult(A[2,1],B[1,3])),xor(galois_mult(A[2,2],B[2,3]),galois_mult(A[2,3],B[3,3])))
	Matrix_Product[3,0]=xor(xor(galois_mult(A[3,0],B[0,0]),galois_mult(A[3,1],B[1,0])),xor(galois_mult(A[3,2],B[2,0]),galois_mult(A[3,3],B[3,0])))
	Matrix_Product[3,1]=xor(xor(galois_mult(A[3,0],B[0,1]),galois_mult(A[3,1],B[1,1])),xor(galois_mult(A[3,2],B[2,1]),galois_mult(A[3,3],B[3,1])))
	Matrix_Product[3,2]=xor(xor(galois_mult(A[3,0],B[0,2]),galois_mult(A[3,1],B[1,2])),xor(galois_mult(A[3,2],B[2,2]),galois_mult(A[3,3],B[3,2])))
	Matrix_Product[3,3]=xor(xor(galois_mult(A[3,0],B[0,3]),galois_mult(A[3,1],B[1,3])),xor(galois_mult(A[3,2],B[2,3]),galois_mult(A[3,3],B[3,3])))
	return Matrix_Product	

def KeyExpansion(Key, Nr, Rcon ):
	####This function takes a secret key as 16 Bytes and ouputs a vector of 44 words, each word of 4 Bytes, thus the total length is 176 Bytes (44 x 4). The resultant keys are used for 11 iterations
	#####Generating a key of 16 Bytes
	Key=np.transpose(np.reshape(Key,(4,4))) 
	
	Key_Expansion_Vector=[] ###This vector will contain the 44 words, each formed of 4 Bytes
	Key_Expansion_Vector.append(Key)  # base 10
	
	for tt in range(0,Nr):
		Key_Init=Key_Expansion_Vector[tt]   

		Key_New=np.zeros((4,4))
		nrow, ncol= Key_New.shape
		Key_Init_Col_0=Key_Init[:,0]  

		Key_Init_Col_3=Key_Init[:,3]    

		Key_Init_Col_3_Complex=Complex_Function(Key_Init_Col_3,tt+1, Rcon)  
	
		for kk in range(0,nrow):
			
			Key_New[kk,0]=np.bitwise_xor(Key_Init_Col_0[kk].astype(int),Key_Init_Col_3_Complex[kk,0].astype(int))   #int
			
		for kk in range(1, ncol):
			for ff in range(0, nrow):
				
				Key_New[ff,kk]=np.bitwise_xor(int(Key_Init[ff,kk]),int(Key_New[ff,kk-1]))
		Key_Expansion_Vector.append(Key_New)
	return Key_Expansion_Vector

def Integer_to_Hex_Function(Key_Expansion_Vector):
	Key_Expansion_Vector_Hex=[]
	for tt in range(0,len(Key_Expansion_Vector)):
		Key=Key_Expansion_Vector[tt]
		nrow, ncol = Key.shape
		Key_Hex=[]
		for jj in range(0,ncol):
			Key_Cols=Key[:,jj]
			
			for ii in range(0,nrow):
				
				Key_Hex.append(hex(int(Key_Cols[ii])))
		Key_Expansion_Vector_Hex.append(Key_Hex)
	return Key_Expansion_Vector_Hex

def Matrix_Int_to_Vect_Hex(Matrix_Int_Input):
	####This function takes as input an integer matrix (4x4) and transforms it to a Vector of 16 hexadecimal values, for example if 113 is an element of the matrix, 113-> 0111|0001-> (71)
	nrow,ncol=Matrix_Int_Input.shape
	Vector_Output_Hexadecimal=[]
	for ii in range(ncol):
		for jj in range(nrow):
			Vector_Output_Hexadecimal.append(hex(int(Matrix_Int_Input[jj,ii])))	

	return Vector_Output_Hexadecimal


# Function to hash the counters
def hash(hex_list): # takes in list of bytes as strings 
		# Concatenate the counters into a single string
		concatenated_list = ''.join(hex_list)
		# Hash the concatenated counters using SHA-256
		hashed_list = hashlib.sha256(concatenated_list.encode('utf-8')).hexdigest() #converts the string into a sequence of bytes. hexdigest returns the hash value as a hexadecimal string representation
		hashed_list = [hashed_list[i:i+2] for i in range(0, len(hashed_list), 2)]
		return hashed_list


def generate_key(key_seed,key_length):
		random.seed(key_seed)
		random_bytes = bytes([random.randint(0, 255) for _ in range(key_length)])  # Generate 16 random bytes
		# Convert random bytes to counters
		key_list=[format(x, '02x') for x in random_bytes] #splits the hashed_list into pairs of elements i.e hex.
		hashed_key=hash(key_list)
		hashed_key=hashed_key[:16]
		return hashed_key


def AES_Encryption(Plain_text,Key):
	#####The plain-text input size is 128 bits (16 Bytes) and the key size is 128 bits (16  Bytes)
	Nr=10 ##Since we are working with AES-128, we have 10 round functions
	####Setting the Rcon, Sbox, InvSbox
	[Rcon, Sbox, InvSbox]=initialization()
	Key_Int=np.zeros((1,16))
	nrow,ncol=Key_Int.shape  
	for tt in range(0,ncol):
		Key_Int[0,tt]=int(Key[tt],16)	  #key_int base 10 while key base 16

	Key_Expansion_Vector=KeyExpansion(Key_Int, Nr, Rcon)
	####Transforming the Key_Expansion_Vector from integer to Hexadecimal just to make you happy :)
	Key_Expansion_Vect_Hex=Integer_to_Hex_Function(Key_Expansion_Vector)
	
	######Setting the mix column invertible matrix K
	#####Mix Column Matrix given as integers given as integers
	K=np.zeros((4,4))
	K[0]=[2,3,1,1]
	K[1]=[1,2,3,1]
	K[2]=[1,1,2,3]
	K[3]=[3,1,1,2]
	####Inverse Mix Column Matrix given as integers given as integers
	Inv_K=np.zeros((4,4))
	Inv_K[0]=[14,11,13,9]
	Inv_K[1]=[9,14,11,13]
	Inv_K[2]=[13,9,14,11]
	Inv_K[3]=[11,13,9,14]
	####Here we are defining the 16 Bytes plain-text vector as hexadecimal values.
	####Insert the Plain-text here as Hexadecimal, Insert the Plain-text here as Hexadecimal, Insert the Plain-text here as Hexadecimal
	
	####Converting the Plain_text vector into Matrix of integers to facilitate the xor operations 
	Plain_text_Intermediate=np.zeros((4,4))
	nrow2,ncol2=Plain_text_Intermediate.shape
	for ii in range(0,nrow2):
		for jj in range(0,ncol2):
			Plain_text_Intermediate[ii,jj]=int(Plain_text[4*ii+jj],16)
	Plain_text_Int_Matrix=np.zeros((4,4))
	Plain_text_Int_Matrix=np.transpose(Plain_text_Intermediate)
	
	######Begining of the Encryption Procedure
	#####Add round Key for iteration 0
	
	#print ('#################################Begin of Encryption Operation at Round 0########################################')
	Plain_text_Iter_0=Add_Round_Key(Key_Expansion_Vector[0],Plain_text_Int_Matrix)
	
	Plain_text_Iter=np.zeros((4,4))
	Plain_text_Iter=Plain_text_Iter_0
	for tt in range(1,Nr):	
		#print ('##########################Begin of Encryption Operation at iteration', tt, '############################################')
		#######Sbox Operation
		Plain_text_Iter_Sbox=Sbox_Operation(Plain_text_Iter, Sbox)
		
		#######Shift Row Operation
		Plain_text_Iter_Shift_Rows=Shift_Rows(Plain_text_Iter_Sbox)
		##########Mix Column Operation
		Plain_Text_Iter_Mix_Cols=Mix_Column_Matrix_Pro(K,Plain_text_Iter_Shift_Rows)
		########Add Round Key Opertaion
		Plain_text_Iter_Round_Key=Add_Round_Key(Key_Expansion_Vector[tt],Plain_Text_Iter_Mix_Cols)
		Plain_text_Iter=Plain_text_Iter_Round_Key
		#print ('##########################End of Encryption Operation at iteration', tt, '############################################')
	#####The last iteration 10 is done without Mix Columns
	#####Sbox Operation for iteration 10
	#print ('#################################Begin of Encryption Operation at Round 10########################################')
	Plain_text_Iter_Sbox=Sbox_Operation(Plain_text_Iter, Sbox)
	
	######Shift Rows Operation for iteration 10
	Plain_text_Iter_Shift_Rows=Shift_Rows(Plain_text_Iter_Sbox)
	
	######Add Round Key for iteration 10
	Cipher_Add_Round_Key=Add_Round_Key(Key_Expansion_Vector[10],Plain_text_Iter_Shift_Rows)
	
	#print ('#################################End of Encryption Operation at Round 10########################################')
	
	#####End of the Encryption Procedure
	Cipher_AES=Matrix_Int_to_Vect_Hex(Cipher_Add_Round_Key)
	#print ('Cipher_AES=', Cipher_AES)
	
	return Cipher_Add_Round_Key


def generate_nonce(nonce_seed,nonce_length):
    # Set the seed for the random number generator
		random.seed(nonce_seed)
		# Generate random bytes
		random_bytes = bytes([random.randint(0, 255) for _ in range(nonce_length)])  # Generate 16 random bytes
		# Convert random bytes to counters
		nonce_list=[format(x, '02x') for x in random_bytes] 
		hashed_nonce=hash(nonce_list)
		hashed_nonce=hashed_nonce[:16]
		return hashed_nonce #output is a hashed list of hex strings


def generate_counters(ctr_seed,nb_of_counters,counter_length):
	counters=[]
	for i in range(nb_of_counters):
		# Set the seed for the random number generator
		random.seed(ctr_seed+i)
		# Generate random bytes
		random_bytes = bytes([random.randint(0, 255) for _ in range(counter_length)])  # Generate 16 random bytes
		# Convert random bytes to counters
		ctr_list=[format(x, '02x') for x in random_bytes] # formats each byte value x as a hexadecimal string and stores each counter as a list  
		counters.append(ctr_list)
	hashed_counters_list=[] # hash the counters 
	for x in counters:
			hashed_counters = hash(x)
			hashed_counters_list.append(hashed_counters[0:16])  # sha256 returns 256 bits but we only need 128	
	return hashed_counters_list # output is a list of lists, where each list resembles a counter. All valyes are hex strings. Length of each couter is 16 bytes. 



def key_for_tag_gen(x,x2,Key):
			#get L which is the encryption of zeros
			x=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
			#transform x to hex strings to input it to AES
			# Group the list of bits into chunks of 8 bits each
			x_bit_chunks = [x[i:i+8] for i in range(0, len(x), 8)]

			# Convert each chunk of 8 bits into a single integer
			x_int_list = [sum(bit << (7 - i) for i, bit in enumerate(chunk)) for chunk in x_bit_chunks] #takes each (index, bit) tuple from enumerate(chunk) and left-shifts (<<) the bit by (7 - i) positions.  Each shift to the left effectively multiplies the value by 2.

			# Convert each integer into its corresponding hexadecimal representation
			x_hex_list = [hex(integer)[2:].zfill(2) for integer in x_int_list] #zfill(2): This method pads the string with leading zeros (if necessary) to ensure that it has a minimum length of 2 characters
			L =AES_Encryption(x_hex_list,Key) # list of integers
			L_vec=Matrix_Int_to_Vect_Hex(L) 
	
			# transform L into list of binary values to input to multiplication function
			L_bit_list=[]
			for L_hex_str in L_vec:
				L_bit_list.append(hex2bin(L_hex_str))

			#convert to list with each bit as an element 
			L_by_bit=[int(bit) for element in L_bit_list for bit in element]

			#multiply L by x and x2 to get k1 and k2 
			poly= arithmetic_on_polynomials_in_𝐺𝐹128()
			k2=poly.multiplication(x2,L_by_bit)
			k1=poly.multiplication(x,L_by_bit)

			#transform k1 and k2 back into int
			k1_bit_chunks = [k1[i:i+8] for i in range(0, len(k1), 8)]
			k2_bit_chunks = [k2[i:i+8] for i in range(0, len(k2), 8)]
			k1_int_list = [sum(bit << (7 - i) for i, bit in enumerate(chunk)) for chunk in k1_bit_chunks]
			k2_int_list = [sum(bit << (7 - i) for i, bit in enumerate(chunk)) for chunk in k2_bit_chunks]

			return k1_int_list,k2_int_list 


def block_list_generation(hashed_nonce,plainText): # this functions return a list of blocks and if these are padded or not 
	P=hashed_nonce+plainText #joining nonce with plain text
	blocks_list=[] #list of blocks in hex format 
	padded=False# this will be used for choosing between k1 and k2 later
	for i in range(0, len(P), 16): 
		blocks_list.append(P[i:i+16]) #grouping each 16 bytes in one block
	
	if len(blocks_list[-1])<16: #checking if  last block needs padding 
		padded=True # this will be used for choosing between k1 and k2 later
		print("bl=",blocks_list[-1])
		blocks_list[-1].append('1')	#fixed str 
		print(blocks_list[-1])
		for i in range(16-len(blocks_list[-1])):
			blocks_list[-1].append('0')	#fixed str
	return blocks_list,padded

#blocks_list,padded=block_list_generation(hashed_nonce,plainText)


def AES_CBC(blocks_list,k1,k2,padded,Key):
	
	#take each block encrypt it and xor with the one after it 
	#start with block zero and directlt encrypt
	CBC_output_list=[]  
	intermediate=AES_Encryption(blocks_list[0],Key)  # returns array of int
	intermediate=intermediate.reshape((1,-1))	
	CBC_output_list.append(intermediate)
	
	for i in range(1,len(blocks_list)-1): # this loop processes all the steps until before the last block
		xor_output=[]
		for byte1, byte2 in zip(intermediate[0], blocks_list[i]):
			byte_xor = xor(int(byte1), int(str(byte2),16))
			xor_output.append(byte_xor)  #xor_oitput will be a list containing the values after the xor
		xor_output = [format(x, '02X')  for x in xor_output]	
		intermediate=AES_Encryption(xor_output,Key).reshape((1,-1)) #after xor is done we encrypt, and the intermediate will be this value
		CBC_output_list.append(intermediate) #list containing int values after encryption 	
	
	# generating Y from the final block 
	final_CBC_output=CBC_output_list[-1]
	final_output_xor_list=[] # this will store the output of xor of the final block
	if padded ==True:
		for byte1, byte2, byte3 in zip(final_CBC_output[0], blocks_list[-1],k2):
			final_output_xor=xor(xor(int(byte1),int(str(byte2),16)),byte3)
			final_output_xor_list.append(final_output_xor)
			
	else:
		for byte1, byte2, byte3 in zip(final_CBC_output[0], blocks_list[-1],k1):
			final_output_xor=xor(xor(int(byte1),int(str(byte2),16)),byte3)
			final_output_xor_list.append(final_output_xor)
			#print("final_output_xor",final_output_xor)

	final_output_xor_list= [format(x, '02X')  for x in final_output_xor_list] #changing from in to hex 
	intermediate=AES_Encryption(final_output_xor_list,Key).reshape((1,-1))	
	CBC_output_list.append(intermediate)  # list of int 	
		
	return CBC_output_list[-1]

#Y= AES_CBC(blocks_list,k1,k2,padded)	


def Tag_generation(counters,Y,Key):
	ctr0=counters[0] 

	#transforms CBC output list from decimal to hex to input it to AES_CBC
	ctr0_encrypted=AES_Encryption(ctr0,Key).reshape((1,-1))	
	tag_list=[]
	
	###xor Y with ctr0_encrypted
	for byte1,byte2 in zip(ctr0_encrypted[0],Y[0]):
		tag=xor(int(byte1),int(byte2))
		tag_list.append(tag)  # tag is a list of int 
	###transform tag into hex	
	Tag_hex=[hex(integer)[2:].zfill(2) for integer in tag_list]
	return Tag_hex

#Tag_hex=Tag_generation(hashed_counters_list,Y)  # tag is a list of int 

def CTR(hashed_counters_list,blocks_list,Key):
	hashed_counters_list=hashed_counters_list[1:]
	cipher_list=[]
	for i in range(len(blocks_list)):
		ctr_encrypted=AES_Encryption(hashed_counters_list[i],Key).reshape((1,-1))	
		
		ctr_xor_list=[]
		for x,y in zip(ctr_encrypted[0],blocks_list[i]):
			ctr_xor=xor(int(x),int(str(y),16))
			
			ctr_xor_list.append(ctr_xor)
		cipher_list.append(ctr_xor_list)

	#transform cipher to hex
	cipher_hex_list =[]
	for i in cipher_list:
		cipher_hex_list.append([hex(integer)[2:].zfill(2) for integer in i])
	return cipher_hex_list	
		
#cipher_hex_list=CTR(hashed_counters_list,blocks_list)

def Cipher_Tag_concat(cipher_hex_list, Tag_hex):
	encrypted_data=cipher_hex_list+[Tag_hex]
	return encrypted_data

#encrypted_data=Cipher_Tag_concat(cipher_hex_list, Tag_hex) ########## needed as output ##########
#print("encrypted data=",encrypted_data)


def AES_CCM_Encryption(nonce_seed,nonce_length,ctr_seed,counter_length,x,x2,plainText,key_seed,key_length):
	hashed_nonce=generate_nonce(nonce_seed,nonce_length)
	blocks_list,padded=block_list_generation(hashed_nonce,plainText)
	Key=generate_key(key_seed,key_length)
	k1,k2=key_for_tag_gen(x,x2,Key)
	Y= AES_CBC(blocks_list,k1,k2,padded,Key)
	nb_of_counters=len(blocks_list)+1  # we want to generate counters od size 128 bits
	hashed_counters_list=generate_counters(ctr_seed,nb_of_counters,counter_length)
	Tag_hex=Tag_generation(hashed_counters_list,Y,Key)
	cipher_hex_list=CTR(hashed_counters_list,blocks_list,Key)
	encrypted_data=Cipher_Tag_concat(cipher_hex_list, Tag_hex)
	print("encrypted data=",encrypted_data)
	return encrypted_data

key_seed=894
key_length=16 # bytes 		
x =[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]
x2=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]	
nonce_seed=123
nonce_length=16 
plainText=['57','45','20','4c','4F','56','45','20','41','55','42','20','41','41','41','41','57','45','20','4c','4F','56','45','20','41','55','42','20','41','41','41','41','57','45','20','4c','4F','56','45','20','41','55','42','20']
counter_length=16 
ctr_seed = 123456  
encrypted_data= AES_CCM_Encryption(nonce_seed,nonce_length,ctr_seed,counter_length,x,x2,plainText,key_seed,key_length) # list of lists. each list consists of 16n hex strings. length =5 (5 sublists). with tag 

def AES_CCM_decryption(encrypted_data, ctr_seed,x,x2,counter_length,key_seed,key_length):
	if len(encrypted_data)>1:
		cipher_text=encrypted_data[:len(encrypted_data)-1] # cipher_text is without tag
		nb_of_counters=len(encrypted_data) # total number of counters with ctr0 to
		counters_list=generate_counters(ctr_seed,nb_of_counters,counter_length)  # generated 17 counters need to be hashed 
		### encrypt the counters
		encrypted_counter_list=[]
		Key=generate_key(key_seed,key_length)
		for i in counters_list:
			encrypted_counter=AES_Encryption(i,Key).reshape((1,-1))	#will return int list 
			encrypted_counter_list.append(encrypted_counter[0])
		CTR_counters_list=encrypted_counter_list[1:]
		
		plain_text=[]
		for i in range(len(cipher_text)):
			xor_value=[hex(xor(int(str(text),16), int(counter)))for text, counter in zip(cipher_text[i],CTR_counters_list[i])]
			plain_text.append(xor_value)

		plain_text= [[hex_string[2:] for hex_string in sublist] for sublist in plain_text]
	
		#regenerate tag to make sure the data is not altered 
		#hashed_nonce_dec=generate_nonce(nonce_seed,16)
		
		k1,k2=key_for_tag_gen(x,x2,Key)
		Y_decryption= AES_CBC(plain_text,k1,k2,True,Key)
		
		tag_dec=Tag_generation(counters_list,Y_decryption,Key)
		verification=tag_dec==encrypted_data[-1]
		return plain_text,tag_dec,verification

	else:
		print("Error: Recieved data is corrupted. Unable to decrypt")
		return ValueError

plain_text,tag_dec,verification=AES_CCM_decryption(encrypted_data, ctr_seed,x,x2,counter_length,key_seed,key_length)
print("Retrieved Plain text=",plain_text)  # list of lists. hex strings. length = 4 (without tag) 
print("Tag=",tag_dec)  # list of hex strings of size 16
print("Verification:",verification) #boolean
