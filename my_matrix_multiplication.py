class Matrix:

  def __init__(self,row,col):
    self.row : int =row
    self.col : int =col
    self.matx : list = []

  def create_matrix(self):
    for i in range(self.row):
      first_matx :list = []
      
      for j in range(self.col):
        valuse : int = int(input(("Enter the element:")))
        first_matx.append(valuse)
      self.matx.append(first_matx)
        

  def matrix_multiplication(self,other):


    

    for i in range(self.row):
    
      for j in range(self.col):
        for k in range(self.row):
         
         self.result_main[i][j] = self.result_main[i][j]+ self.matx[i][k]*other.matx[k][j]
         
    return self.result_main
  
  def empty_matrix_ini_zero(self):
    self.result_main : list = []
    for i in range(self.row):
      self.result : list = []
      for j in range(self.col):
         self.result.append(0)
      self.result_main.append(self.result)

    for i in self.result_main:
      print(i)

    
  def display_matrix(self):
    for i in self.matx:
      print(i)

  def display_matrix_multiplication(self):
    for i in self.result_main:
      print(i)


def main():
  print("For Matrix A:")
  row : int = int(input("Enter the number of row:"))
  col : int = int(input("Enter the number of coloum:"))
  print("Enter the element of matrix A:")
  obj : Matrix = Matrix(row,col)
  obj.create_matrix()
  print("For Matrix B:")
  row2 : int = int(input("Enter the number of row:"))
  col2 : int = int(input("Enter the number of coloum:"))
  print("Enter the element of matrix B:")
  obj2 : Matrix = Matrix(row2,col2)
  obj2.create_matrix()
  print("Display of matrix A:")
  obj.display_matrix()
  print("Display of matrix B:")
  obj2.display_matrix()

  if col != row2:
      print("Matrix multiplication is not possible!!!!")
  else:
     
        print("Empty list:")
        obj.empty_matrix_ini_zero()
        # multiplication of two matrix
        obj.matrix_multiplication(obj2)
        print("Final Matrix:")
        obj.display_matrix_multiplication()

main()