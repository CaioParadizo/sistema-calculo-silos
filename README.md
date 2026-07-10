# Sistema de Cálculo de Tonelagem de Silos

## Sobre o Projeto

O Sistema de Cálculo de Tonelagem de Silos foi desenvolvido para substituir uma planilha Excel utilizada operacionalmente para cálculo da tonelagem dos silos.

O objetivo do projeto **não é reproduzir a estrutura do Excel**, mas sim reproduzir exatamente sua regra de negócio, eliminando todas as limitações impostas pela planilha, como PROCV bidimensional, índices auxiliares e células de apoio.

Toda a lógica foi migrada para um backend profissional utilizando FastAPI, SQLAlchemy e MySQL.

---

# Objetivos

* Eliminar dependência do Excel para os cálculos.
* Centralizar toda a regra de negócio no backend.
* Permitir integração futura com sistemas externos.
* Registrar histórico completo das medições.
* Disponibilizar API documentada via Swagger.
* Preparar a aplicação para uma interface web em React.

---

# Tecnologias

## Backend

* Python 3.14+
* FastAPI
* SQLAlchemy 2.x
* MySQL
* PyMySQL
* OpenPyXL
* Pandas
* Uvicorn

## Frontend (em desenvolvimento)

* React
* CSS puro

---

# Arquitetura

A arquitetura do projeto segue rigorosamente o padrão:

```
React

↓

Routes

↓

Services

↓

Repositories

↓

MySQL
```

## Responsabilidades

### Routes

Recebem as requisições HTTP.

Não possuem regra de negócio.

---

### Services

Contêm toda a regra operacional.

Calculam:

* Cubagem
* Casos especiais
* Escolha da tabela correta
* Gravação do histórico

---

### Repositories

Responsáveis apenas pelas consultas ao banco.

Nenhuma regra de negócio é implementada nesta camada.

---

### Banco de Dados

Responsável apenas pelo armazenamento das informações.

---

# Estrutura do Projeto

```
backend/

├── data/
│   └── calculo de cales e fundentes 2.xlsx
│
├── database/
│   └── models.py
│
├── repositories/
│   └── calibracao_repository.py
│
├── routes/
│   └── calculadora.py
│
├── schemas/
│   └── calculadora_schema.py
│
├── scripts/
│   └── importar_calibracao.py
│
├── services/
│   ├── calculadora.py
│   └── calculo_service.py
│
├── app.py
├── config.py
├── db.py
└── requirements.txt
```

---

# Banco de Dados

Banco:

```
silos
```

## Tabelas

### calibracao

Tabela principal de consulta.

Campos:

* id
* valor_lateral
* cubagem
* toneladas

---

### n_sub

Utilizada quando:

```
Valor Central > Valor Lateral
```

Campos:

* id
* valor_central
* toneladas

---

### n_descendo

Utilizada quando:

```
Valor Lateral > Valor Central
```

Campos:

* id
* valor_lateral
* toneladas

---

### resultado_medicao

Histórico de todas as medições.

Campos:

* id
* silo
* valor_lateral
* valor_central
* cubagem
* toneladas
* data_hora

---

# Fluxo do Sistema

```
Operador

↓

Seleciona o silo

↓

Informa Valor Lateral

↓

Informa Valor Central

↓

Calculadora

↓

Calcula Cubagem

↓

Seleciona automaticamente
a tabela correta

↓

Consulta o banco

↓

Obtém a tonelagem

↓

Grava histórico

↓

Retorna o resultado
```

---

# Regra de Negócio

## Cubagem

```
Cubagem = Valor Lateral - Valor Central
```

---

## Casos Especiais

### Sem Medição

```
VL = 0

VC = 0
```

Resultado:

```
SEM MEDIÇÃO
```

---

### Silo Cheio

```
VL < 5.61
```

Resultado:

```
MAIS QUE 1160t

SILO CHEIO

REALIZAR CÁLCULO MANUAL
```

---

### Tabela Principal

Quando:

```
-3.5 <= Cubagem <= 1.8
```

Consulta:

```
calibracao
```

---

### Add Cases

Quando a cubagem estiver fora do intervalo da tabela principal.

#### Valor Lateral > Valor Central

Consulta:

```
n_descendo
```

#### Valor Central > Valor Lateral

Consulta:

```
n_sub
```

---

# Importação da Planilha

A planilha Excel é utilizada apenas para popular o banco de dados.

Após a importação, todas as consultas são realizadas diretamente no MySQL.

Executar:

```
python -m scripts.importar_calibracao
```

---

# Executando o Projeto

## Instalar dependências

```
pip install -r requirements.txt
```

---

## Configurar o arquivo .env

Exemplo:

```
DATABASE_URL=mysql+pymysql://usuario:senha@localhost:3306/silos
```

---

## Iniciar a API

```
python -m uvicorn app:app --reload
```

---

## Swagger

```
http://127.0.0.1:8000/docs
```

---

# Situação Atual

## Backend

* ✔ MySQL
* ✔ SQLAlchemy
* ✔ Importador da planilha
* ✔ Cálculo de cubagem
* ✔ Consulta da tabela principal
* ✔ Consulta N Sub
* ✔ Consulta N Descendo
* ✔ Casos especiais
* ✔ Histórico das medições
* ✔ Swagger
* ✔ Validação operacional comparada ao Excel

---

## Próximas Etapas

* Desenvolvimento do frontend React.
* Dashboard operacional.
* Consulta ao histórico.
* Relatórios.
* Testes automatizados.
* Deploy.

---

# Autor

**Caio Glauco de Souza Paradizo**

Projeto desenvolvido como uma evolução de uma planilha operacional para um sistema web profissional, mantendo integralmente a regra de negócio utilizada no processo industrial.
