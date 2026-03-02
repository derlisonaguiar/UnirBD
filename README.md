# 📊 Projeto de Consolidação e Tratamento de Banco de Dados (Fase de Teste)

## 📌 Objetivo

Este projeto tem como finalidade consolidar múltiplos arquivos CSV de diferentes unidades em um único banco de dados tratado, com foco em:

- Padronização de CPF
- Identificação de duplicidades
- Verificação de nomes semelhantes
- Geração de versões controladas do banco

O projeto está em fase de teste antes da implementação definitiva em servidor central.

---

# 🗂️ Estrutura da Pasta do Projeto

Crie uma pasta com a seguinte estrutura:

1️⃣ 01_unificar_bancos.py
2️⃣ 02_padronizar_nomes.py
3️⃣ 03_cpf_padronizado.py
4️⃣ 04_tratar_duplicados.py
5️⃣ 05_nomes_parecidos.py

projeto/
│
├── 01_unificar_bancos.py
├── 02_padronizar_nomes.py
├── 03_cpf_padronizado.py
├── 04_tratar_duplicados.py
├── 05_nomes_parecidos.py
│
├── banco1.csv
├── banco2.csv
├── banco3.csv
│
└── README.md

Como Renomear Seus Arquivos

Se você quiser usar outros nomes, basta alterar no arquivo:

📄 01_unificar_bancos.py

Procure esta linha:

arquivos = ["fcc.csv", "esclusive.csv", "prime.csv"]

E substitua pelos nomes dos seus arquivos:

arquivos = ["meu_arquivo1.csv", "clientes.csv", "base_antiga.csv"]

Colunas Esperadas

Para funcionamento completo do sistema, o banco deve conter pelo menos:

NOME
CPF


Como Executar

Execute os arquivos na seguinte ordem:

python 01_unificar_bancos.py
python 02_padronizar_nomes.py
python 03_cpf_padronizado.py
python 04_tratar_duplicados.py
python 05_nomes_parecidos.py


Arquivos Gerados

Após a execução completa, o sistema gera:

Arquivo	Descrição
01_banco_unificado.csv	União dos bancos
02_banco_padronizado.csv	Nomes padronizados
03_banco_cpf_padronizado.csv	CPF limpo (somente números)
04_cpfs_duplicados.csv	Lista de CPFs duplicados
05_banco_sem_duplicados.csv	Base final sem duplicações
06_nomes_parecidos.csv	Possíveis duplicações por similaridade


Como Funciona a Lógica
🔹 Padronização de Nome

Remove acentos

Remove caracteres especiais

Mantém apenas letras e espaços

Converte para MAIÚSCULO

🔹 Padronização de CPF

Remove pontos e traços

Mantém apenas números

🔹 Detecção de Duplicados

Verifica CPF repetido

Mantém apenas o primeiro registro

🔹 Detecção de Nomes Parecidos

Utiliza SequenceMatcher

Similaridade mínima padrão: 85%

Gera relatório para análise manual

📈 Complexidade Técnica

Unificação: O(n)

Remoção de duplicados: O(n)

Comparação de nomes: O(n²)

⚠ Para bases muito grandes (> 20.000 registros), a etapa de nomes parecidos pode ficar lenta.

🛠 Tecnologias Utilizadas

Python 3.x

Pandas

Regex

Unicodedata

Difflib

 Objetivo do Projeto

Este projeto simula um fluxo real de tratamento de dados utilizado em:

Análise de dados

Engenharia de dados

Limpeza de base cadastral

Preparação para BI

Auditoria de base

 Autor

Derlison Nascimento Aguiar

Projeto desenvolvido para estudo e aplicação prática de tratamento de dados em Python.

 Possíveis Melhorias Futuras

Validação real de CPF

Interface gráfica

Pipeline automático único

Otimização da busca por similaridade

Exportação de relatório estatístico

 Considerações Finais

Este projeto demonstra:

Organização de código

Estrutura modular

Pipeline de tratamento de dados

Boas práticas em Python

Aplicação prática de ETL