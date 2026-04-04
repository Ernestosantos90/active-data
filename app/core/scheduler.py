import schedule
import time
from typing import Callable

from .logger import log


class Scheduler:
    """Agendador de tarefas"""

    def __init__(self):
        self.jobs = []

    def add_job(self, func: Callable, interval_minutes: int):
        """Adiciona tarefa agendada"""
        job = schedule.every(interval_minutes).minutes.do(func)
        self.jobs.append(job)
        log.info(
            f"Tarefa agendada: {func.__name__} a cada {interval_minutes} minutos"
        )

    def start(self):
        """Inicia o agendador"""
        log.info("Agendador iniciado")
        while True:
            schedule.run_pending()
            time.sleep(60)  # Verifica a cada minuto

    def stop(self):
        """Para o agendador"""
        schedule.clear()
        log.info("Agendador parado")


scheduler = Scheduler()
