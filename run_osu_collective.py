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

class base_osu_collective(rfm.RunOnlyRegressionTest):
    valid_systems = ['*']
    valid_prog_environs = ['*']
    osu = fixture(build_osu, scope = 'environment')
    time_limit = '0d0h20m0s'
    message_size=parameter(["8","8192","1048598","1073741824"])
    num_nodes=parameter([1,2,4,8,16])
    num_tasks_per_node=8

    num_cpus_per_task = 1

    @run_after('init')
    def set_task_count(self):
        self.num_tasks = self.num_nodes*self.num_tasks_per_node
    @run_before('run')
    def prepare_run(self):
        self.test_path=f"{self.osu.stagedir}/libexec/osu-micro-benchmarks/mpi"
        self.prerun_cmds = [f'module load craype', f'module load PrgEnv-cray', f'cd {self.test_path}/collective']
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
class osu_allreduce(base_osu_collective):
    descr = "Test osu collective allreduce"
    test_name = "Osu allreduce"

    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_allreduce",f"-m {self.message_size}:{self.message_size}"]
    @performance_function("μs")
    def perf(self):
        return self.latency()

@rfm.simple_test
class osu_iallreduce(base_osu_collective):
    descr = "Test osu collective iallreduce"
    test_name = "Osu iallreduce"

    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_iallreduce",f"-m {self.message_size}:{self.message_size}"]

    @performance_function("μs")
    def perf(self):
        return self.latency()


@rfm.simple_test
class osu_bcast(base_osu_collective):
    descr = "Test osu collective bcast"
    test_name = "Osu bcast"

    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_bcast",f"-m {self.message_size}:{self.message_size}"]

    @performance_function("μs")
    def perf(self):
        return self.latency()

@rfm.simple_test
class osu_alltoall(base_osu_collective):
    descr = "Test osu collective alltoall"
    test_name = "Osu alltoall"

    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_alltoall",f"-m {self.message_size}:{self.message_size}"]

    @performance_function("μs")
    def perf(self):
        return self.latency()

@rfm.simple_test
class osu_allgather(base_osu_collective):
    descr = "Test osu collective allgather"
    test_name = "Osu allgather"

    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_allgather",f"-m {self.message_size}:{self.message_size}"]

    @performance_function("μs")
    def perf(self):
        return self.latency()


@rfm.simple_test
class osu_gather(base_osu_collective):
    descr = "Test osu collective gather"
    test_name = "Osu gather"

    @run_before("run")
    def prepare_test(self):
        test_path = self.osu.stagedir
        self.executable_opts = ["osu_gather",f"-m {self.message_size}:{self.message_size}"]

    @performance_function("μs")
    def perf(self):
        return self.latency()

