import time
import multiprocessing


class CLI_Spinner:
    def __init__(self, speed = 0.1, message = None) -> None:
        self.speed = speed
        self.message = message
        self.process = multiprocessing.Process(
            target = self.spin,
            args = (),
            name = 'CLI Spinner'
        )
        
    def spin(self):
        spinner = ['-', '\\', '|', '/']
        i = 0
        if self.message:
            print(self.message)
        while True:
            print(f'\r{spinner[i]}', end = '', flush = True)
            i += 1
            if i >= len(spinner):
                i = 0
            time.sleep(self.speed)
    
    def start(self):
        self.process.start()
    
    def stop(self, message = None):
        if not self.process.is_alive():
            print('WARNING: CLI spinner is not running.')
        else:
            self.process.terminate()
            self.process.join()
            if message:
                print(message)
            print()
            
    def clear(self):
        print('\r ', end = '', flush = True)
        print('\r', end = '', flush = True) 