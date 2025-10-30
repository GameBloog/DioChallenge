"""
CRIADOR DE ARQUIVOS DE TESTE
============================
Cria arquivos de exemplo para testar o ransomware simulado.
"""

import os
import random
import string

# Diretório de teste
TEST_DIR = "./test_files"

# Tipos de arquivos para criar
FILE_TYPES = {
    'txt': 5,   # 5 arquivos .txt
    'pdf': 2,   # 2 arquivos .pdf (simulados)
    'jpg': 3,   # 3 arquivos .jpg (simulados)
}

def create_directory():
    """Cria diretório de teste se não existir"""
    if not os.path.exists(TEST_DIR):
        os.makedirs(TEST_DIR)
        print(f"[✓] Diretório criado: {TEST_DIR}")
    else:
        print(f"[→] Diretório já existe: {TEST_DIR}")

def generate_text_content():
    """Gera conteúdo de texto aleatório"""
    contents = [
        """Este é um arquivo de teste para demonstração de ransomware.
        
IMPORTANTE: Este arquivo será criptografado durante o teste.
Você poderá recuperá-lo usando o script decryptor.py

Conteúdo: Documento de texto #{num}
Data de criação: Arquivo de teste educacional
Propósito: Demonstração de conceitos de segurança

Lembre-se: Em um ataque real, você não teria acesso
ao decryptor sem pagar o resgate (o que NUNCA deve ser feito!).

Medidas de proteção:
- Backups regulares (3-2-1 rule)
- Antivírus atualizado
- Firewall configurado
- Conscientização do usuário
- Atualizações de segurança em dia
""",
        """RELATÓRIO CONFIDENCIAL - ARQUIVO DE TESTE

Este documento simula um arquivo importante que seria
alvo de um ataque de ransomware.

Seções do documento:
1. Introdução
2. Desenvolvimento
3. Conclusão
4. Referências

Em um cenário real, este tipo de arquivo conteria:
- Dados financeiros sensíveis
- Informações de clientes
- Propriedade intelectual
- Documentos legais
- Registros médicos

Por isso é crucial manter backups e seguir boas práticas
de segurança cibernética.

Arquivo #{num} - Teste Educacional
""",
        """LISTA DE TAREFAS - ARQUIVO #{num}

☐ Implementar backup automático
☐ Configurar antivírus
☐ Ativar firewall
☐ Habilitar MFA em todas as contas
☐ Treinar equipe em segurança
☐ Revisar políticas de senha
☐ Testar plano de recuperação
☐ Atualizar software regularmente

PRIORIDADE ALTA:
- Backup é a ÚLTIMA linha de defesa contra ransomware
- NUNCA pague resgates (não garante recuperação)
- Denuncie às autoridades

Este é um arquivo de teste para fins educacionais.
Teste do sistema de criptografia/descriptografia.
"""
    ]
    
    return random.choice(contents)

def create_txt_files(count):
    """Cria arquivos de texto"""
    print(f"\n[→] Criando {count} arquivos .txt...")
    
    for i in range(1, count + 1):
        filename = f"documento_{i:02d}.txt"
        filepath = os.path.join(TEST_DIR, filename)
        
        content = generate_text_content().replace("{num}", str(i))
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"    [✓] {filename}")

def create_pdf_files(count):
    """Cria arquivos PDF simulados (na verdade são texto)"""
    print(f"\n[→] Criando {count} arquivos .pdf (simulados)...")
    
    for i in range(1, count + 1):
        filename = f"relatorio_{i:02d}.pdf"
        filepath = os.path.join(TEST_DIR, filename)
        
        # Simula um PDF (conteúdo de texto para demonstração)
        content = f"""%PDF-1.4 (ARQUIVO SIMULADO PARA TESTE)
Este não é um PDF real, apenas simula um para o teste.

RELATÓRIO FINANCEIRO #{i}
========================

AVISO: Este é um arquivo de TESTE para demonstração
de ransomware educacional.

Em um PDF real, haveria:
- Gráficos e tabelas
- Dados formatados
- Imagens incorporadas
- Metadados

Criado para fins educacionais de segurança cibernética.
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"    [✓] {filename}")

def create_jpg_files(count):
    """Cria arquivos JPG simulados (texto representando imagem)"""
    print(f"\n[→] Criando {count} arquivos .jpg (simulados)...")
    
    for i in range(1, count + 1):
        filename = f"foto_{i:02d}.jpg"
        filepath = os.path.join(TEST_DIR, filename)
        
        # Simula uma imagem (conteúdo binário simulado)
        # Em um teste real, seria uma imagem de verdade
        content = f"""JFIF (ARQUIVO SIMULADO PARA TESTE)

Este não é um JPG real, apenas simula para demonstração.

IMAGEM #{i}
Dimensões simuladas: 1920x1080
Formato: JPG (simulado)
Tamanho: ~500KB (simulado)

Em uma imagem real JPG, você veria:
- Dados binários comprimidos
- Headers EXIF com metadados
- Informações de câmera/localização
- Thumbnails embutidos

Este arquivo é apenas para teste educacional
de ransomware simulado.

{'X' * 100}  # Simula dados binários
{'Y' * 100}
{'Z' * 100}
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"    [✓] {filename}")

def create_readme():
    """Cria README no diretório de teste"""
    readme_content = """# ARQUIVOS DE TESTE - NÃO DELETAR

Este diretório contém arquivos de teste para demonstração
do ransomware simulado.

## O que acontece durante o teste:

1. Os arquivos nesta pasta serão CRIPTOGRAFADOS
2. Você não conseguirá abrir/ler os arquivos
3. Uma nota de resgate será criada
4. Use decryptor.py para DESCRIPTOGRAFAR

## Importante:

⚠️ Este é um TESTE EDUCACIONAL seguro!
✓ Arquivos podem ser recuperados com decryptor.py
✓ A chave de descriptografia fica salva localmente
✓ Nenhum dado real está em risco

## Não use em produção!

Este exercício é apenas para:
- Entender como ransomware funciona
- Aprender sobre defesas
- Praticar resposta a incidentes
- Fins educacionais

NUNCA execute em sistemas reais de produção!
"""
    
    readme_path = os.path.join(TEST_DIR, "README.md")
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print(f"    [✓] README.md criado")

def list_created_files():
    """Lista todos os arquivos criados"""
    print(f"\n{'='*60}")
    print("ARQUIVOS CRIADOS:")
    print('='*60)
    
    files = os.listdir(TEST_DIR)
    files.sort()
    
    for file in files:
        filepath = os.path.join(TEST_DIR, file)
        size = os.path.getsize(filepath)
        print(f"  • {file:30s} ({size:6d} bytes)")
    
    print('='*60)
    print(f"Total: {len(files)} arquivos\n")

def main():
    """Função principal"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║         CRIADOR DE ARQUIVOS DE TESTE                      ║
║         Para Demonstração de Ransomware                   ║
╚═══════════════════════════════════════════════════════════╝

Este script cria arquivos de teste que serão usados
para demonstrar o funcionamento do ransomware simulado.

Arquivos a serem criados:
""")
    
    for ext, count in FILE_TYPES.items():
        print(f"  • {count} arquivos .{ext}")
    
    confirm = input("\n[?] Deseja criar os arquivos de teste? (sim/não): ").lower()
    if confirm != 'sim':
        print("[!] Operação cancelada.")
        return
    
    print("\n[→] Iniciando criação de arquivos...\n")
    
    # Criar diretório
    create_directory()
    
    # Criar arquivos por tipo
    create_txt_files(FILE_TYPES['txt'])
    create_pdf_files(FILE_TYPES['pdf'])
    create_jpg_files(FILE_TYPES['jpg'])
    
    # Criar README
    print("\n[→] Criando arquivo README...")
    create_readme()
    
    # Listar arquivos criados
    list_created_files()
    
    print("╔══════════════════════════════════════════════════════════╗")
    print("║           ✅ ARQUIVOS CRIADOS COM SUCESSO!               ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print("\n[→] Próximos passos:")
    print("    1. Execute: python ransomware.py")
    print("    2. Observe os arquivos sendo criptografados")
    print("    3. Execute: python decryptor.py para recuperar\n")

if __name__ == "__main__":
    main()