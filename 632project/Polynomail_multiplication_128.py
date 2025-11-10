class arithmetic_on_polynomials_in_𝐺𝐹128:
    irreducible_polynomials = [0] * 129  # Initialize the list with zeros
    irreducible_polynomials[0] = 1
    irreducible_polynomials[121] = 1
    irreducible_polynomials[126] = 1
    irreducible_polynomials[127] = 1
    irreducible_polynomials[128] = 1
   

    XOR_polynomials = [0] * 128
    XOR_polynomials [120] = 1
    XOR_polynomials [125] = 1
    XOR_polynomials [126] = 1
    XOR_polynomials [127] = 1
 


    def __init__(self):
        self.irreducible_poly = self.irreducible_polynomials

    
    def multiplication (self, first_polynomail, second_polynomail):
        store_value = []
        index=0
        repeat=0
        
      
        while (repeat <= len(first_polynomail) -1 ):
       
            index +=1
            store_value.append(second_polynomail[:])
            if second_polynomail[0] == 1:
                second_polynomail.insert(len(first_polynomail),0)
                second_polynomail.pop(0)    
                xor_poly = self.XOR_polynomials
                second_polynomail = [ a ^ b for a,b in zip(second_polynomail ,xor_poly)]
                
            
            else:
                second_polynomail.insert(len(first_polynomail),0)
                second_polynomail.pop(0)
                
            repeat = repeat +1
                
        result =  [0 for _ in range(len(first_polynomail))]  
    

        for i in range(len(first_polynomail) -1, -1, -1):

            if first_polynomail[i] == 0:
                continue
            else:
               
                result = [value_in_list1 ^ value_in_list2 for value_in_list1, value_in_list2 in zip(result, store_value[len(first_polynomail) - i -1])]         
    
        return result           

                    




poly= arithmetic_on_polynomials_in_𝐺𝐹128()
first_poly = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
second_poly= [1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1]
mult=poly.multiplication(first_poly,second_poly)
#print(mult)


