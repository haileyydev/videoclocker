import argparse

from src import gpu_handler

class ArgumentParser:
    def __init__(self):
        self.parser = argparse.ArgumentParser()
        self.parser.add_argument('--gpuboost', type=int, help='gpu boost clock (mhz)')
        self.parser.add_argument('--memboost', type=int, help='mem boost clock (mhz)')
        self.parser.add_argument('--turbo', type=int, help='turbo mode (0 or 1)')
        self.parser.add_argument('--power', type=int, help='power limit (watts)')
        self.parser.add_argument('--quit', type=int, help='quit')
    
    def parse(self, gpu: gpu_handler.GPU):
        args = self.parser.parse_args()
        if args.gpuboost is not None:
            gpu.boost_video_clock(args.gpuboost)
        if args.memboost is not None:
            gpu.boost_mem_clock(args.memboost)
        if args.power is not None:
            gpu.power_limit(args.power)
        if args.turbo is not None:
            if args.turbo == 0:
                gpu.reset_gpu_clocks()
                gpu.reset_mem_clocks()
            else:
                gpu.lock_gpu_clocks(100000)
                gpu.lock_mem_clocks(100000)
        if args.quit is not None:
            exit()