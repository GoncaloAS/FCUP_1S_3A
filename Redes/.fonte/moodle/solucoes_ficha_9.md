# Soluções da Ficha de Exercícios nº 9

*Última alteração: segunda-feira, 14 de setembro de 2026 às 17:44*

1. 0.0.0.0 é um endereço inválido que só pode ser usado como endereço de origem para indicar que o cliente ainda não tem endereço IP. 255.255.255.255 é o endereço de *broadcast*  local, usado como endereço de destino para entregar a todos os nós nessa ligação / LAN.

 

2.a) Sabemos que cada sub-rede precisa de dois endereços extra, um para identificar a rede e outro para o endereço de *broadcast* . Por exemplo, se um departamento precisa de 10 endereços, na prática precisam de ser alocados 12. Solução possível (não única):

 

• Dep C: 71 máquinas–Rede: 193.136.37.0/25 – Mascara: 255.255.255.128 – Broadcast: 193.136.37.127 – IP range : 193.136.37.1 - 193.136.37.126 • Dep D: 37 máquinas–Rede: 193.136.37.128/26 – Mascara: 255.255.255.192 – Broadcast: 193.136.37.191 – IP range : 193.136.37.129 - 193.136.37.190 • Dep B: 19 máquinas–Rede: 193.136.37.192/27 – Mascara: 255.255.255.224 – Broadcast: 193.136.37.223 – IP range : 193.136.37.193 - 193.136.37.222 • Dep A: 10 máquinas–Rede: 193.136.37.224/27 – Mascara: 255.255.255.224 – Broadcast: 193.136.37.255 – IP range : 193.136.37.225 - 193.136.37.254

 

2.b) Rota específica para uma máquina (*host-specific* )

 

2.c) 2 bits, que permitem especificar 2^2^=4 endereços, dois reservados para a rede e broadcast, os outros dois para terminais e/ou *routers* .

 

3.a)

 

- Computador na rede doméstica: 192.168.1.23
- Interface interna do *router*  NAT: não se consegue saber dos pacotes
- Interface externa do *router*  NAT: 89.155.236.7
- Servidor *web*  na Internet: 193.136.39.12

 

```
3.b) Na Internet: Src=193.136.39.12:80, Dst=89.155.236.7:62318
     Na rede interna: Src=193.136.39.12:80, Dst=192.168.1.23:33516
```

 

 

3.c) *Port forwarding*  da porta 80 para a porta 80 do endereço IP interno (privado) do servidor

 

3.d) Se quisesse pôr outros serviços a correr nesse servidor (e.g., ssh, email, etc.) seria necessário adicionar mais entradas de *port forwarding* .

 

3.e) Sim, mas externamente teria que ser visto numa porta diferente.

 

4. Normalmente, um datagrama IPv6 é encapsulado numa trama da camada de ligação de dados, ficando no campo de dados dessa trama. Ao encapsular em IPv4, fica também no campo de dados do datagrama IPv4, funcionando o túnel como uma ligação (de dados) virtual entre os endereços IP de origem e destino do datagrama IPv4.

 

5.a) Com o cliente na rede interna é criada uma entrada (dinâmica) na tabela de NAT quando sai o primeiro pacote. Com o servidor na rede interna, quando chega o primeiro pacote não se sabe para que máquina da rede interna deve ser reenviado a menos que previamente se tenha criado uma entrada estática na tabela de NAT (*port forwarding* )

 

5.b) Porque nós *peer-to-peer*  funcionam simultaneamente como clientes e como servidores. Para solucionar, podem criar-se manualmente entradas de *port forwarding* , usar UPnP (ou outro mecanismo similar) para automatizar esse processo, ou usar um nó na rede pública (Internet) que funcione como intermediário (ver slides).

 

6.a) São endereços que nunca podem circular na Internet pública e, por isso, podem ser usados em redes privadas (isoladas ou por trás de um NAT) sem consumir endereços IP públicos (escassos) nem problemas de duplicação.

 

6.b) 
10.0.0.0 — 10.255.255.255 (/8) 1 classe A
172.16.0.0 — 172.31.255.255 (/12) 16 classe B
192.168.0.0 — 192.168.255.255 (/16) 256 classe C
169.254.0.0 — 169.254.255.255 (/16) 1 classe B (só APIPA)

 

6.c) Através de um NAT que traduz o endereço privado para um público (pertencente ao *router*  NAT)

 

6.d) Que o prefixo tem 24 bits de comprimento, ficando os restantes 8 para a identificação do *host* .
