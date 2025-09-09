# Analisador de IP Simples

Uma ferramenta básica em Python para analisar e classificar endereços IP baseada em regras de segurança de rede.

## 📋 Funcionalidades

- **Detecção automática de redes locais**: Identifica automaticamente as redes locais ativas no seu computador
- **Sistema de quarentena**: Mantém uma lista de IPs considerados perigosos ou bloqueados
- **Classificação inteligente**: Classifica IPs em três categorias:
  - 🟢 **SEGURO**: IPs que pertencem às suas redes locais
  - 🔴 **QUARENTENA**: IPs que estão na lista de bloqueio
  - 🟡 **EXTERNO**: IPs externos que não estão em quarentena

## 🚀 Instalação

### Pré-requisitos
- Python 3.6 ou superior
- pip (gerenciador de pacotes do Python)

### Passo 1: Instalar dependências
```bash
pip install -r requirements.txt
```

Ou instalar manualmente:
```bash
pip install psutil
```

### Passo 2: Configurar arquivo de quarentena
O arquivo `quarentena.txt` já vem com alguns IPs de exemplo. Você pode editá-lo para adicionar ou remover IPs conforme necessário.

## 💻 Como Usar

1. **Execute o programa**:
   ```bash
   python analisador_ip.py
   ```

2. **O programa mostrará**:
   - As redes locais identificadas no seu sistema
   - Quantos IPs estão carregados na quarentena

3. **Digite um IP para análise**:
   - O programa pedirá para você inserir um endereço IP
   - Digite o IP e pressione Enter
   - O resultado da classificação será exibido

4. **Para sair**:
   - Digite `sair` quando solicitado

## 📝 Exemplos de Uso

### Testando um IP local
```
Digite o IP que deseja analisar: 192.168.1.10
IP: 192.168.1.10 -> CLASSIFICAÇÃO: 🟢 SEGURO (Rede Local: 192.168.1.0/24)
```

### Testando um IP externo
```
Digite o IP que deseja analisar: 8.8.8.8
IP: 8.8.8.8 -> CLASSIFICAÇÃO: 🟡 EXTERNO
```

### Testando um IP em quarentena
```
Digite o IP que deseja analisar: 192.168.1.101
IP: 192.168.1.101 -> CLASSIFICAÇÃO: 🔴 QUARENTENA
```

### IP inválido
```
Digite o IP que deseja analisar: 999.999.999.999
ERRO: '999.999.999.999' não parece ser um endereço de IP válido.
```

## ⚙️ Configuração

### Arquivo de Quarentena (`quarentena.txt`)
- Um IP por linha
- Linhas em branco são ignoradas
- Exemplo:
  ```
  192.168.1.101
  10.0.0.50
  172.16.0.100
  ```

### Modificando as Regras
O arquivo `analisador_ip.py` contém a função `classificar_ip()` onde você pode modificar as regras de classificação conforme suas necessidades.

## 🔧 Estrutura do Projeto

```
ANALIZADOR/
├── analisador_ip.py    # Script principal
├── quarentena.txt      # Lista de IPs em quarentena
├── requirements.txt    # Dependências do projeto
└── README.md          # Este arquivo
```

## 🛡️ Segurança

Esta ferramenta é apenas para fins educacionais e análise básica. Para ambientes de produção, considere:
- Implementar logs de auditoria
- Adicionar autenticação
- Usar bases de dados de ameaças mais robustas
- Implementar validações adicionais

## 📚 Bibliotecas Utilizadas

- **psutil**: Para obter informações das interfaces de rede
- **ipaddress**: Para manipulação e validação de endereços IP (biblioteca padrão do Python)
- **socket**: Para constantes de rede (biblioteca padrão do Python)

## 🤝 Contribuição

Sinta-se à vontade para fazer melhorias no código:
1. Adicione novas regras de classificação
2. Implemente interface gráfica
3. Adicione suporte para IPv6
4. Integre com APIs de threat intelligence

## 📄 Licença

Este projeto é de código aberto e pode ser usado livremente para fins educacionais.
