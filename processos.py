import psutil
import logging

logging.basicConfig(
        
        level=logging.INFO,
        format="%(asctime)s | %(message)s | %(levelname)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        
        )

logger = logging.getLogger(__name__)



def encontrar_o_processo():
    
    encontrado = []
    """essa funcao faz o loop para encontrar o processo do firefox 
    e faz o append no encotrado[]"""

    for proc in psutil.process_iter(["name","pid","username","nice"]):

        try:

            nome_processo = input("Digite o nome do processo")
            if proc.info['name'] == nome_processo:
                logger.info("Processo do firefox foi encontrado")
                encontrado.append(proc.info) 

        except (psutil.NoSuchProcess):
            logger.info("Processo nao encontrado")
            pass
    
    if encontrado:
        nice = encontrado[-1]['nice']
        
        "sera que consigo pegar os filhos dos filhos ?"
        
        if nice == 10:
            pid = encontrado[-1]['pid']
            pai = psutil.Process(pid)
            filhos = pai.children(recursive=True)

            for filho in filhos:
                logger.info(f"Processos filhos encontrados {filho}")
            
            logger.info("O processo ja esta com 10 nice")
        else:
            pid = encontrado[-1]['pid']

            logger.info("Pid do processo encontrado")
            
            try:
                p = psutil.Process(pid).nice(10)
                logger.info("Processo convertido para 10 nice")
    
            
            except (psutil.NoSuchProcess, psutil.AccessDenied, OSError) as e:
                print(e)
    else:
        logger.info("Processo nao foi encontrado")


def main():

    encontrar_o_processo()


if __name__ == "__main__":
    logger.info("Iniciando")
    main()
