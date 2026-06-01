import multiprocessing as mp #библиотеки
import random
import time

def generator(conn, count=1000): 
    number = [random.randint(-1_000_000, 1_000_000) for _ in range(count)] #создаем список из рандомных чисел
    conn.send(number) #отправляем список
    conn.close() #закрываем
    print(f"Сгенерировано {len(number)} чисел")

def squarer(conn):
    numbers = conn.recv() #ждем данные 
    conn.close() #закрываем, когда получили
    kv = [n ** 2 for n in numbers] #возводим каждое число в квадрат
    print(f"Первые 5 квадратов: {kv[:5]}") 
    return kv #возврвщаем список квадратов

def run_processes(count=1000):
    parent_conn, child_conn = mp.Pipe() #создаем связи с двумя концами
    p_gen = mp.Process(target=generator, args=(parent_conn, count)) #первый процесс для чисел 
    p_sqr = mp.Process(target=squarer, args=(child_conn,)) #второй процесс для квадратов

    start = time.time() #время начала работы
    p_gen.start() #запускаем первый проесс
    p_sqr.start() #запускаем второй процесс
    p_gen.join() #ждем окончание первого процесса
    p_sqr.join() #теперь второго
    end = time.time() - start #считаем общее время их работы
    print(f"Общее время работы: {end:.3f} секунд")
    return end

