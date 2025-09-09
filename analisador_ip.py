import ipaddress
import psutil
import socket

# --- A "Memória" da nossa IA ---
QUARANTINE_FILE = 'quarentena.txt'

def carregar_ips_quarentena():
    """Carrega a lista de IPs em quarentena a partir de um arquivo de texto."""
    try:
        with open(QUARANTINE_FILE, 'r') as f:
            # Usamos um set para uma verificação mais rápida
            return {line.strip() for line in f if line.strip()}
    except FileNotFoundError:
        print(f"Aviso: Arquivo '{QUARANTINE_FILE}' não encontrado. Nenhuma quarentena será aplicada.")
        return set()

def obter_redes_locais():
    """
    Identifica todas as redes locais ativas no computador.
    Retorna uma lista de objetos de rede (ex: 192.168.1.0/24).
    """
    redes = []
    # psutil.net_if_addrs() retorna um dicionário com todas as interfaces de rede
    for interface, snics in psutil.net_if_addrs().items():
        for snic in snics:
            # Queremos apenas as conexões IPv4
            if snic.family == socket.AF_INET:
                ip = snic.address
                netmask = snic.netmask
                # Ignoramos o endereço de loopback (127.0.0.1)
                if ip and netmask and not ip.startswith('127.'):
                    # Cria um objeto de rede que entende o intervalo de IPs
                    rede = ipaddress.ip_network(f'{ip}/{netmask}', strict=False)
                    redes.append(rede)
    return redes

# --- O "Cérebro" da nossa IA: O Classificador ---
def classificar_ip(ip_para_analisar, redes_locais, ips_em_quarentena):
    """
    Aplica as regras para classificar um endereço IP.
    """
    # Validação do IP de entrada
    try:
        ip_obj = ipaddress.ip_address(ip_para_analisar)
    except ValueError:
        return f"ERRO: '{ip_para_analisar}' não parece ser um endereço de IP válido."

    # Regra 2 (Prioridade Máxima): Verificar Quarentena
    if str(ip_obj) in ips_em_quarentena:
        return f"IP: {ip_obj} -> CLASSIFICAÇÃO: 🔴 QUARENTENA"

    # Regra 3: Verificar se pertence a alguma rede local
    for rede in redes_locais:
        if ip_obj in rede:
            return f"IP: {ip_obj} -> CLASSIFICAÇÃO: 🟢 SEGURO (Rede Local: {rede})"

    # Regra 4: Se não for nenhum dos anteriores, é externo
    return f"IP: {ip_obj} -> CLASSIFICAÇÃO: 🟡 EXTERNO"

# --- Interface para o Usuário (Como usar a ferramenta) ---
if __name__ == "__main__":
    print("--- Analisador de IP Simples ---")
    
    # Carrega as configurações iniciais
    ips_em_quarentena = carregar_ips_quarentena()
    redes_locais = obter_redes_locais()

    if not redes_locais:
        print("ERRO CRÍTICO: Não foi possível identificar nenhuma rede local ativa.")
    else:
        print("Redes locais identificadas ('seguras'):")
        for rede in redes_locais:
            print(f"  - {rede}")
        
        if ips_em_quarentena:
            print(f"IPs em quarentena carregados: {len(ips_em_quarentena)}")
        
        print("\nDigite 'sair' para fechar o programa.")

        # Loop principal para analisar IPs
        while True:
            ip_usuario = input("\nDigite o IP que deseja analisar: ").strip()
            if ip_usuario.lower() == 'sair':
                break
            
            resultado = classificar_ip(ip_usuario, redes_locais, ips_em_quarentena)
            print(resultado)
