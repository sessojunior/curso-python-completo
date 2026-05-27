# Matplotlib
import matplotlib.pyplot as plt

# Criar um gráfico de linha
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]

plt.plot(x, y)
plt.xlabel('Eixo X')
plt.ylabel('Eixo Y')
plt.title('Gráfico de Linha')
plt.show()

# Gráfico de barras
categorias = ['A', 'B', 'C', 'D', 'E']
valores = [5, 7, 3, 8, 6]
plt.bar(categorias, valores)
plt.xlabel('Categorias')
plt.ylabel('Valores')
plt.title('Gráfico de Barras')
plt.show()

# Gráfico de pizza
labels = ['Categoria A', 'Categoria B', 'Categoria C']
sizes = [30, 45, 25]
plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title('Gráfico de Pizza')
plt.show()

