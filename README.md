# Projetos do curso WMBarros

Aqui ficam os exercícios que fui fazendo no curso de lógica de programação (HTML, JavaScript e um pouco de Python). Cada pasta é uma parte diferente do curso.

## lpe.javascript

É o site com os exemplos de JavaScript. Para ver, abra `lpe.javascript/index.html` no navegador. Não precisa instalar nada.

A página inicial tem um card para cada módulo:

- IntroducaoJS: variáveis, operações básicas e os primeiros exercícios.
- ManipulacaoDOM: pegar o que a pessoa digitou com `querySelector` e `getElementById`, usar `addEventListener` e mostrar o resultado na tela ou em um `alert`. O exemplo 2 é uma calculadora (somar, subtrair, dividir e multiplicar).
- ValidacaoCampos: checar se os campos estão vazios, se a idade é número, etc.
- Condicionais: `if / else if` com operadores relacionais (`>`, `<`, `!=`) e lógicos (`&&`, `||`). Tem validação de idade e de senha, número dentro de um intervalo e média de notas.
- LacoRepeticao: `for`, `while` e `do while`. Os dois últimos são um joguinho de adivinhar o número 7.
- ArraysObjetos: guardar nomes e idades em arrays, criar um objeto `pessoa` e juntar os dois (uma lista de objetos percorrida com `forEach`).
- FuncaoAsyncAwait: um pedido de comida que mostra, passo a passo, a diferença de esperar com `async` e `await`.

Todas as páginas usam o mesmo `style.css`.

## aula-027-api-rest

API em Python com Flask, feita para rodar no Docker.

- `app.py` junta tudo: cada exemplo e exercício está em um arquivo separado e vira uma rota (Blueprint).
- `exemplos/` tem cálculos, condicionais, manipulação de arquivos e uma consulta de cotação do dólar numa API externa.
- `exercicios/` tem os exercícios de cálculos, coleções, condicionais, laço de repetição, arquivos, consulta de CEP e as páginas HTML que chamam o Python com `fetch` (média ponderada, temperatura, juros simples, estoque e dividir conta).

Para rodar:

```
cd aula-027-api-rest
docker compose up --build
```

Depois dá para testar as rotas no navegador, por exemplo `http://localhost:5008/primeira-chamada`.

## Outros arquivos

- `index.html` e `style.css` na raiz: página de anotações do curso ("Banco de Conhecimento" e "Módulos do Curso").
- `exer.py`: um teste rápido em Python, guardar nomes de alunos em uma lista.
- `_arquivo_antigo/`: exercícios antigos que não uso mais.
- `Template.rar`: arquivo compactado que veio junto com o curso.
