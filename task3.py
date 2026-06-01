import asyncio #библиотеки
import time

class Asinc: 
    def __init__(self, zd):
        self.zd = zd #список задержек

    async def _task(self, zd, task_id):
        print('Асинхронное выполнение:')
        print(f"Задача {task_id} запущена, задержка {zd} сек")
        await asyncio.sleep(zd) #замораживается эта задача и выполняются другие
        print(f"Задача {task_id} завершена")
        return zd

    async def run_async(self):
        start = time.time() #время начала работы
        task = [self._task(d, i+1) for i, d in enumerate(self.zd)] #создаем список корутин
        await asyncio.gather(*task) #запускаем все одновременно и ждем их конца
        end = time.time() - start #считаем потраченное время
        print(f"Асинхронное выполнение заняло: {end:.2f} сек")
        return end

    def run(self):
        start = time.time() #время начала работы
        for i, zd in enumerate(self.zd, 1): #цикл
            print('Последовательное выполнение')
            print(f"Задача {i} запущена, задержка {zd} сек")
            time.sleep(zd) #замораживаем 
            print(f"Задача {i} завершена")
        end = time.time() - start #считаем потраченное время
        print(f"Последовательное выполнение заняло: {end:.2f} сек")
        return end


def run_comparison(zd=None):  
    processor = Asinc(zd) #объект со списком задержек
    print(f"Задачи с задержками: {zd}\n")
    time_async = asyncio.run(processor.run_async()) #запускаем асинхронно
    time = processor.run() #запускаем синхронный метод
    print(f"Асинхронное выполнение: {time_async:.2f} сек")
    print(f"Последовательное выполнение: {time:.2f} сек")
    print(f"Быстрее в {time / time_async:.1f} раз")