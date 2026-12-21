# Fundamentos da Segurança da Informação

Este documento reúne conceitos fundamentais de segurança da informação, aplicações e redes, servindo como base de conhecimento para as skills de cibersegurança do agente.

## 1. Fundamentos da Segurança da Informação

### Vulnerabilidade

Uma vulnerabilidade é uma fraqueza em um sistema, aplicação, rede ou processo que pode ser explorada e comprometer sua segurança.

Exemplos:
- Falhas de programação;
- Configurações incorretas;
- Sistemas desatualizados;
- Portas e serviços desnecessariamente expostos;
- Falhas de autenticação e controle de acesso.

### Ameaça

Uma ameaça representa uma situação, evento ou agente que pode explorar uma vulnerabilidade e causar danos a um sistema ou informação.

Exemplos:
- Malware;
- Ransomware;
- Ataques de engenharia social;
- Acesso não autorizado;
- Exploração de falhas conhecidas.

### Risco

O risco representa a possibilidade de ocorrência de um evento prejudicial e suas consequências.

Sua avaliação considera principalmente:
- Probabilidade de ocorrência ou exploração;
- Impacto potencial.

A classificação do risco deve considerar o contexto, as evidências disponíveis e os controles de segurança existentes.

## 2. Princípios da Segurança da Informação

A tríade CIA representa três princípios fundamentais:

### Confidencialidade

Garantir que somente pessoas ou sistemas autorizados tenham acesso às informações.

Exemplos de proteção:
- Controle de acesso;
- Criptografia;
- Autenticação.

### Integridade

Garantir que informações e sistemas não sejam alterados indevidamente.

Exemplos de proteção:
- Hashes criptográficos;
- Controle de alterações;
- Assinaturas digitais.

### Disponibilidade

Garantir que sistemas, serviços e informações estejam acessíveis quando necessário.

Exemplos de proteção:
- Backups;
- Redundância;
- Monitoramento;
- Proteção contra ataques de negação de serviço.

## 3. Segurança de Aplicações

### SQL Injection

SQL Injection é uma vulnerabilidade que ocorre quando dados fornecidos pelo usuário são incorporados inadequadamente a consultas SQL.

Uma das principais medidas de prevenção é utilizar consultas parametrizadas, evitando que entradas sejam interpretadas como comandos SQL.

Referência: CWE-89.

### Armazenamento de senhas

Senhas não devem ser armazenadas em texto puro.

Devem ser utilizados algoritmos próprios para armazenamento seguro de senhas, como:
- Argon2id;
- bcrypt;
- scrypt;
- PBKDF2.

Esses algoritmos utilizam mecanismos como salt e processamento computacional para dificultar ataques de força bruta.

### Princípio do menor privilégio

Usuários, aplicações e serviços devem possuir somente as permissões necessárias para executar suas funções.

Isso reduz os impactos de acessos indevidos e comprometimentos.

## 4. Segurança de Redes

### Protocolos TCP e UDP

TCP e UDP são protocolos da camada de transporte utilizados na comunicação entre dispositivos.

- TCP: oferece comunicação orientada à conexão e mecanismos de entrega confiável.
- UDP: oferece comunicação sem estabelecimento prévio de conexão e menor sobrecarga.

A utilização de um ou outro depende das necessidades do serviço.

### Portas e serviços

Portas permitem identificar serviços de comunicação em dispositivos.

Uma porta aberta indica que existe um serviço aceitando ou aguardando conexões. Isso não representa automaticamente uma vulnerabilidade.

A análise deve considerar:
- Serviço associado;
- Necessidade operacional;
- Exposição à rede;
- Configuração;
- Autenticação;
- Atualizações disponíveis.

### Firewall

Firewall é um mecanismo de segurança que controla o tráfego de rede conforme regras definidas.

Pode permitir ou bloquear conexões de entrada e saída.

Exemplos:
- UFW;
- nftables;
- iptables;
- Windows Defender Firewall;
- pf.

Uma boa configuração deve seguir o princípio do menor privilégio e evitar a exposição desnecessária de serviços.

### VPN

VPN (Virtual Private Network) estabelece um canal de comunicação protegido entre dispositivos ou redes.

Pode ser utilizada para:
- Acesso remoto seguro;
- Comunicação entre redes;
- Proteção do tráfego durante a transmissão.

Exemplos de tecnologias:
- WireGuard;
- OpenVPN.

Uma VPN não garante, isoladamente, a segurança dos dispositivos conectados ou dos serviços acessados.

### Proxy

Proxy é um intermediário entre clientes e servidores que pode controlar, encaminhar e registrar o tráfego de rede.

Existem duas categorias principais:

- Forward proxy: atua em nome dos clientes, geralmente controlando conexões de saída.
- Reverse proxy: atua em nome dos servidores, geralmente recebendo e encaminhando conexões de entrada.

Pode ser utilizado para filtragem, controle de acesso, terminação TLS e balanceamento de carga.

### Segmentação de rede

Consiste em dividir uma rede em segmentos ou zonas para controlar a comunicação entre diferentes dispositivos e sistemas.

Ajuda a limitar acessos indevidos e reduzir o impacto de incidentes.

### NAT

NAT (Network Address Translation) permite traduzir endereços IP durante a comunicação entre redes.

É frequentemente utilizado em redes domésticas e corporativas, mas não deve ser considerado um substituto para firewall ou outros mecanismos de segurança.

### DMZ

DMZ (Demilitarized Zone) é uma zona de rede isolada utilizada para disponibilizar serviços que precisam ser acessíveis por redes externas, limitando o acesso direto à rede interna.

### IDS e IPS

- IDS (Intrusion Detection System): monitora atividades e identifica possíveis comportamentos maliciosos.
- IPS (Intrusion Prevention System): pode identificar e bloquear atividades suspeitas automaticamente.

Ambos auxiliam na detecção e prevenção de incidentes de segurança.

### Redes sem fio

Redes Wi-Fi devem utilizar mecanismos modernos de autenticação e criptografia.

Boas práticas incluem:
- Utilizar WPA2-AES ou WPA3 quando disponíveis;
- Evitar senhas fracas;
- Atualizar firmware dos equipamentos;
- Desativar recursos desnecessários;
- Separar redes de convidados de redes internas.

## 5. Avaliação e classificação de vulnerabilidades

### CVE

CVE (Common Vulnerabilities and Exposures) é um sistema de identificação de vulnerabilidades conhecidas.

### CWE

CWE (Common Weakness Enumeration) classifica tipos de fraquezas de segurança que podem originar vulnerabilidades.

### CVSS

CVSS (Common Vulnerability Scoring System) é um padrão utilizado para avaliar a severidade de vulnerabilidades por meio de métricas.

A pontuação deve ser calculada com informações suficientes sobre a vulnerabilidade e seu contexto.

### MITRE ATT&CK

MITRE ATT&CK é uma base de conhecimento que organiza táticas e técnicas utilizadas por adversários durante atividades maliciosas.

Pode auxiliar na compreensão de comportamentos de ataque e no planejamento de medidas defensivas.

## 6. Boas práticas de segurança

- Manter sistemas, aplicações e equipamentos atualizados;
- Utilizar autenticação forte;
- Aplicar o princípio do menor privilégio;
- Monitorar eventos e atividades suspeitas;
- Realizar backups periódicos;
- Corrigir vulnerabilidades identificadas;
- Configurar firewalls adequadamente;
- Evitar exposição desnecessária de serviços;
- Utilizar criptografia nas comunicações;
- Segmentar redes conforme as necessidades;
- Revisar periodicamente configurações e controles de segurança.

## 7. Princípios de análise defensiva

Durante uma análise de segurança:

- Diferenciar evidências de hipóteses;
- Não considerar toda porta aberta como vulnerabilidade;
- Avaliar riscos conforme o contexto;
- Justificar classificações de severidade;
- Recomendar correções compatíveis com o ambiente;
- Validar se as medidas implementadas funcionam;
- Realizar testes somente em ambientes próprios ou autorizados.