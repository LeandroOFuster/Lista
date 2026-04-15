# matriz = [
    # [7,8,6],
    # [5,9,10],
    # [8,7,6]
# ]
# print(matriz[0][1])

estoque = [ 
    ["Teclado", 10, 120.00], 
    ["Mouse", 3, 80.00], 
    ["Monitor", 2, 950.00] 
] 

for produto in estoque: 
    if produto[1] < 5: 
        print(f"Atenção: estoque baixo para o produto {produto[0]}") 