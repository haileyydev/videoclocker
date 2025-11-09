from pynvml import *

class GPU:
    def __init__(self, index: int = 0):
        nvmlInit()
        self.gpu = nvmlDeviceGetHandleByIndex(index)
    
    def boost_video_clock(self, freq: int):
        nvmlDeviceSetGpcClkVfOffset(self.gpu, freq)

    def boost_mem_clock(self, freq: int):
        nvmlDeviceSetMemClkVfOffset(self.gpu, freq*2)

    def power_limit(self, limit: int):
        nvmlDeviceSetPowerManagementLimit(self.gpu, limit*1000)

    def lock_gpu_clocks(self, freq: int):
        nvmlDeviceSetGpuLockedClocks(self.gpu, freq, freq)
    
    def lock_mem_clocks(self, freq: int):
        nvmlDeviceSetMemoryLockedClocks(self.gpu, freq*2, freq*2)

    def reset_gpu_clocks(self):
        nvmlDeviceResetGpuLockedClocks(self.gpu)
    
    def reset_mem_clocks(self):
        nvmlDeviceResetMemoryLockedClocks(self.gpu)

    def get_mem_clocks(self):
        return nvmlDeviceGetClockInfo(self.gpu, NVML_CLOCK_MEM)

    def get_gpu_clocks(self):
        return nvmlDeviceGetClockInfo(self.gpu, NVML_CLOCK_GRAPHICS)
    
    def get_power_limits(self):
        return nvmlDeviceGetPowerManagementLimitConstraints(self.gpu)
    
    def get_power_recommendation(self):
        return nvmlDeviceGetPowerManagementDefaultLimit(self.gpu)

    def get_name(self):
        return nvmlDeviceGetName(self.gpu)