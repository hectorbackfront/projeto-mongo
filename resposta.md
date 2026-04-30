# Respostas - Catálogo de E-commerce MongoDB

## Exercício 1 - Criação e Coleções

```js
use loja_virtual

db.produtos.insertOne({
  nome: "Smartphone Galaxy A15",
  categoria: "Eletronicos",
  preco: 1299.90,
  marca: "Samsung",
  armazenamento: "128GB",
  cor: "Azul"
})

db.produtos.insertMany([
  { nome: "MongoDB na Pratica", categoria: "Livros", preco: 79.90, autor: "Joao Silva", editora: "Tech Books", paginas: 320 },
  { nome: "Camiseta Basica", categoria: "Roupas", preco: 49.90, tamanho: "M", cor: "Preta", material: "Algodao" }
])
```

## Exercício 2 - Consultas e Filtros

```js
db.produtos.find()
db.produtos.find({ preco: { $gt: 100 } })
db.produtos.find({ categoria: "Eletronicos" })
db.produtos.find({}, { nome: 1, preco: 1, _id: 0 })
```

## Exercício 3 - Atualização Dinâmica

```js
db.produtos.updateOne({ nome: "Smartphone Galaxy A15" }, { $set: { preco: 1199.90 } })
db.produtos.updateMany({}, { $set: { estoque: 100 } })
db.produtos.updateMany({ categoria: "Roupas" }, { $set: { promocao: true } })
```

## Exercício 4 - Exclusão de Dados

```js
db.produtos.deleteOne({ nome: "MongoDB na Pratica" })
db.produtos.deleteMany({ categoria: "Eletronicos" })
```