# dct2201-banco-de-dados
Atividades e projetos da disciplina Banco de Dados

## Tarefa 03 — Docker, MariaDB e Administração de SGBD

Os arquivos desta atividade estão localizados na pasta `tarefa03/`.

### Arquivos da atividade

- `docker-compose.yml`: configuração dos serviços MariaDB e CloudBeaver.
- `.env.example`: exemplo das variáveis de ambiente necessárias.
- `.gitignore`: lista de arquivos que não devem ser versionados.
- `setup.sql`: criação do banco de dados, tabelas e usuários.
- `povoamento.sql`: inserção dos autores e livros utilizados nos testes.
- `consultas.sql`: consultas SQL obrigatórias da atividade.

### Segurança

O arquivo `.env` contém configurações locais e senhas reais, portanto não deve ser enviado ao repositório. Utilize `.env.example` como referência para configurar o ambiente.

## Tarefa 05 — Acesso a Dados: Driver Direto e ORM

Os arquivos desta atividade estão localizados na pasta `tarefa05/`.

### Arquivos da atividade

- `acesso_direto.py`: conexão direta com o MariaDB utilizando MySQL Connector/Python, inserção de registros e consulta com `INNER JOIN`.
- `com_orm.py`: implementação do mapeamento objeto-relacional utilizando SQLAlchemy, com relacionamento entre autores e livros e consulta utilizando `joinedload`.
- `requirements.txt`: lista das dependências Python necessárias para executar os programas.
- `.gitignore`: lista de arquivos e pastas que não devem ser versionados.
- `README.md`: instruções sobre a organização e execução do projeto.

### Segurança

O arquivo `.env` contém configurações locais e senhas reais, portanto não deve ser enviado ao repositório. Ele está listado no `.gitignore` para evitar seu versionamento.
