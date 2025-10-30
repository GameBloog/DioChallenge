# 🛡️ Simulação de Malwares Educacionais em Python

> ⚠️ **AVISO IMPORTANTE**: Este projeto tem fins **estritamente educacionais**. Todos os códigos devem ser executados apenas em ambientes controlados e isolados. O uso malicioso de qualquer parte deste código é ilegal e antiético.

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Ransomware Simulado](#ransomware-simulado)
- [Keylogger Simulado](#keylogger-simulado)
- [Medidas de Defesa e Prevenção](#medidas-de-defesa-e-prevenção)
- [Como Executar (Ambiente Seguro)](#como-executar)
- [Aprendizados](#aprendizados)
- [Referências](#referências)

---

## 🎓 Sobre o Projeto

Este projeto foi desenvolvido como parte de um desafio educacional para compreender o funcionamento prático de malwares comuns (Ransomware e Keylogger) e aprender sobre estratégias de defesa e mitigação.

### Objetivos

- ✅ Entender como ransomwares criptografam arquivos
- ✅ Compreender técnicas de captura de teclas (keylogging)
- ✅ Identificar vulnerabilidades exploradas por malwares
- ✅ Estudar medidas de prevenção e detecção
- ✅ Praticar programação defensiva e segurança

---

## 🔧 Tecnologias Utilizadas

- **Python 3.8+**
- **cryptography** - para criptografia simétrica (Fernet)
- **pynput** - para captura de eventos de teclado
- **smtplib** - para envio de emails (simulação)
- **os, sys** - manipulação de arquivos e sistema

---

## 🔐 Ransomware Simulado

### Como Funciona

O ransomware simulado demonstra três etapas principais:

1. **Geração de Chave**: Cria uma chave de criptografia usando Fernet (AES-128)
2. **Criptografia**: Percorre arquivos de teste e os criptografa
3. **Mensagem de Resgate**: Exibe uma nota exigindo "pagamento"
4. **Descriptografia**: Script separado que reverte o processo

### Fluxo de Ataque

```
[Infecção] → [Geração de Chave] → [Criptografia de Arquivos] 
           → [Nota de Resgate] → [Aguarda Pagamento]
```

### Características Implementadas

- ✅ Criptografia simétrica forte (Fernet)
- ✅ Varredura de diretórios específicos
- ✅ Geração de nota de resgate (`RANSOMWARE_NOTE.txt`)
- ✅ Script de recuperação (decryptor)
- ✅ Limitado a pasta de teste (segurança)

### Código de Exemplo

```python
from cryptography.fernet import Fernet
import os

# Gera chave de criptografia
key = Fernet.generate_key()
cipher = Fernet(key)

# Criptografa arquivo
with open('test_file.txt', 'rb') as f:
    data = f.read()
    
encrypted = cipher.encrypt(data)

with open('test_file.txt', 'wb') as f:
    f.write(encrypted)
```

### Medidas de Segurança no Código

- ⚠️ Funciona apenas em pasta `/test_files`
- ⚠️ Requer confirmação explícita do usuário
- ⚠️ Salva chave localmente para recuperação
- ⚠️ Limite de 10 arquivos processados

---

## ⌨️ Keylogger Simulado

### Como Funciona

O keylogger captura teclas digitadas e demonstra:

1. **Captura Básica**: Registra todas as teclas em arquivo `.txt`
2. **Modo Furtivo**: Execução em background sem janela visível
3. **Envio por Email**: Transmite logs automaticamente

### Fluxo de Captura

```
[Tecla Pressionada] → [Listener Detecta] → [Salva em Log] 
                    → [Envia por Email (opcional)]
```

### Características Implementadas

- ✅ Captura de teclas alfanuméricas e especiais
- ✅ Registro com timestamp
- ✅ Detecção de teclas especiais (Enter, Backspace, etc.)
- ✅ Modo background (stealth)
- ✅ Envio automático por SMTP

### Código de Exemplo

```python
from pynput import keyboard

def on_press(key):
    try:
        with open('keylog.txt', 'a') as f:
            f.write(f'{key.char}')
    except AttributeError:
        with open('keylog.txt', 'a') as f:
            f.write(f'[{key}]')

# Inicia listener
listener = keyboard.Listener(on_press=on_press)
listener.start()
```

### Medidas de Segurança no Código

- ⚠️ Timeout de 60 segundos
- ⚠️ Arquivo de log visível
- ⚠️ Mensagem de aviso ao iniciar
- ⚠️ Tecla de emergência para parar (ESC)

---

## 🛡️ Medidas de Defesa e Prevenção

### Contra Ransomware

#### 1. **Backup Regular**
- Backup 3-2-1: 3 cópias, 2 mídias diferentes, 1 offsite
- Backups offline e imutáveis
- Testes periódicos de restauração

#### 2. **Segmentação de Rede**
- Isolamento de sistemas críticos
- Controle de acesso por privilégio mínimo
- Microsegmentação com VLANs

#### 3. **Antivírus e EDR**
- Soluções de Endpoint Detection and Response
- Atualização constante de assinaturas
- Análise comportamental

#### 4. **Patches e Atualizações**
- Correção imediata de vulnerabilidades críticas
- Gerenciamento centralizado de patches
- Sistemas sempre atualizados

#### 5. **Conscientização**
- Treinamento sobre phishing
- Simulações de ataques
- Políticas de segurança claras

### Contra Keyloggers

#### 1. **Antimalware Avançado**
- Detecção de comportamento suspeito
- Monitoramento de hooks de teclado
- Sandbox para programas desconhecidos

#### 2. **Autenticação Multifator (MFA)**
- Mesmo com senha roubada, acesso é bloqueado
- Tokens físicos ou apps autenticadores
- Biometria quando possível

#### 3. **Teclados Virtuais**
- Para dados sensíveis (senhas bancárias)
- Dificulta captura por keylogger
- Uso em conjunto com outras medidas

#### 4. **Monitoramento de Processos**
- Verificar processos em execução
- Ferramentas como Process Explorer
- Alertas de novos serviços

#### 5. **Princípio do Privilégio Mínimo**
- Não usar conta admin para navegação
- Limitar permissões de aplicativos
- UAC ativado no Windows

### Ferramentas Recomendadas

| Categoria | Ferramenta | Descrição |
|-----------|-----------|-----------|
| Antivírus | Windows Defender / Kaspersky | Proteção em tempo real |
| Firewall | pfSense / Windows Firewall | Controle de tráfego |
| Backup | Veeam / Acronis | Backup automatizado |
| Sandbox | Sandboxie / Windows Sandbox | Execução isolada |
| Monitoramento | Wireshark / Process Monitor | Análise de rede e processos |

---

## 🚀 Como Executar (Ambiente Seguro)

### Pré-requisitos

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### Executar Ransomware (CUIDADO!)

```bash
cd ransomware

# 1. Criar arquivos de teste
python create_test_files.py

# 2. Executar ransomware (criptografa)
python ransomware.py

# 3. Descriptografar
python decryptor.py
```

### Executar Keylogger (CUIDADO!)

```bash
cd keylogger

# Modo básico (60 segundos)
python keylogger.py

# Modo com envio de email (configurar credenciais antes)
python keylogger_stealth.py
```

### ⚠️ Avisos Críticos

1. **NUNCA execute em sistema de produção**
2. **Use máquina virtual isolada** (VirtualBox, VMware)
3. **Desconecte da rede** durante testes
4. **Faça snapshot antes** de executar
5. **Não compartilhe chaves ou logs reais**

---

## 📚 Aprendizados

### Técnicos

- Criptografia simétrica é rápida mas requer gerenciamento de chaves
- Hooks de teclado são surpreendentemente simples de implementar
- Python facilita prototipagem de conceitos de segurança
- Detecção comportamental é mais eficaz que assinaturas

### Segurança

- **Defesa em profundidade** é essencial (múltiplas camadas)
- Backup é a última linha de defesa contra ransomware
- MFA mitiga grande parte dos ataques de keylogger
- Conscientização do usuário é crítica (elo mais fraco)

### Éticos

- Conhecimento de malware é ferramenta, não arma
- Responsabilidade ao compartilhar código sensível
- Importância de disclosure responsável
- Impacto real de ataques cibernéticos

---

## 📖 Referências

### Documentação Oficial

- [Python Official Documentation](https://docs.python.org/3/)
- [Cryptography Library](https://cryptography.io/en/latest/)
- [pynput Documentation](https://pynput.readthedocs.io/)
- [smtplib Python Module](https://docs.python.org/3/library/smtplib.html)

### Recursos sobre Segurança

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK Framework](https://attack.mitre.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [SANS Institute Resources](https://www.sans.org/security-resources/)

### Artigos e Guias

- [How Ransomware Works - Krebs on Security](https://krebsonsecurity.com/)
- [Keylogger Detection and Prevention](https://www.csoonline.com/)
- [Malware Analysis Techniques](https://www.malwarebytes.com/blog)

---

## 📄 Licença

Este projeto é disponibilizado para fins educacionais. Consulte o arquivo `LICENSE` para mais detalhes.

**Uso responsável e ético é obrigatório.**

---

## 🤝 Contribuições

Contribuições educacionais são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

---

**⚠️ Lembre-se: Com grandes poderes vêm grandes responsabilidades. Use este conhecimento para proteger, não para atacar.**