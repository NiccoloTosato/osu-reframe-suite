# SPDX-FileCopyrightText: 2026 Niccolo Tosato niccolo.tosato@yahoo.it
#
# SPDX-License-Identifier: MIT

import os
import time
import re
from packaging.version import parse as parse_version

import reframe as rfm
import reframe.utility.typecheck as typ
import reframe.utility.sanity as sn


from osu_build_class import build_osu

class base_osu_onesided(rfm.RunOnlyRegressionTest):
    valid_systems = ['*']
    valid_prog_environs = ['*']
    osu = fixture(build_osu, scope = 'environment')
    time_limit = '0d0h5m0s'
    message_size=parameter(["8", "8192", "1048598", "536870912"])
    num_tasks_per_node_param=parameter([1,2])
    num_tasks = 2
    num_cpus_per_task = 1
    @run_after('init')
    def set_task_count(self):
        self.num_tasks_per_node=self.num_tasks_per_node_param

    @run_before('run')
    def prepare_run(self):
        self.test_path=f"{self.osu.stagedir}/libexec/osu-micro-benchmarks/mpi"
        self.prerun_cmds = [f'module load craype', f'module load PrgEnv-cray', f'cd {self.test_path}/one-sided']
        self.executable="srun"

    @sanity_function
    def retcode(self):
        return sn.assert_eq(self.job.exitcode,0)

    def latency(self):
        pattern = rf"^{self.message_size}\s+(\d+\.\d+)"
        return sn.extractsingle(
            pattern, 
            self.stdout,          
            tag=(1),       
            conv=float            
        )
    def bandwidth(self):
        pattern = rf"^{self.message_size}\s+(\d+\.\d+)"
        return sn.extractsingle(
            pattern, 
            self.stdout,          
            tag=(1),       
            conv=float            
        )
    
@rfm.simple_test
class osu_put_bw(base_osu_onesided):
    descr = "Test osu one-sided, put bandwidth"
    test_name = "Osu put bandwidth"
    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_put_bw",f"-m {self.message_size}:{self.message_size}"]
    @performance_function("MB/s")
    def perf(self):
        return self.bandwidth()

@rfm.simple_test
class osu_put_bibw(base_osu_onesided):
    descr = "Test osu one-sided, put bidirectional bandwidth"
    test_name = "Osu put bidirectional bandwidth"
    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_put_bibw",f"-m {self.message_size}:{self.message_size}"]
    @performance_function("MB/s")
    def perf(self):
        return self.bandwidth()

@rfm.simple_test
class osu_get_bw(base_osu_onesided):
    descr = "Test osu one-sided, get bandwidth"
    test_name = "Osu get bandwidth"
    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_get_bw",f"-m {self.message_size}:{self.message_size}"]
    @performance_function("MB/s")
    def perf(self):
        return self.bandwidth()

@rfm.simple_test
class osu_get_latency(base_osu_onesided):
    descr = "Test osu one-sided, get latency"
    test_name = "Osu get latency"
    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_get_latency",f"-m {self.message_size}:{self.message_size}"]
    @performance_function("μs")
    def perf(self):
        return self.latency()

        
@rfm.simple_test
class osu_put_latency(base_osu_onesided):
    descr = "Test osu one-sided, put latency"
    test_name = "Osu put latency"
    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_put_latency",f"-m {self.message_size}:{self.message_size}"]
    @performance_function("μs")
    def perf(self):
        return self.latency()

        
