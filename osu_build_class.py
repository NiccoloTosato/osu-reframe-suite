# SPDX-FileCopyrightText: 2026 Niccolo Tosato niccolo.tosato@yahoo.it
#
# SPDX-License-Identifier: MIT

import os
import reframe as rfm
import reframe.utility.typecheck as typ
import reframe.utility.sanity as sn

class fetch_osu(rfm.RunOnlyRegressionTest):
    descr = "Fetch osu"
    version = variable(str,value='7.5.2')
    executable = 'wget'
    local = True
    @sanity_function
    def validate_download(self):
        return sn.assert_eq(self.job.exitcode,0)
    @run_before('run')
    def prepare_download(self):
        self.url = f"https://mvapich.cse.ohio-state.edu/download/mvapich/osu-micro-benchmarks-{self.version}.tar.gz"
        self.executable_opts = [f"{self.url}"]
        

class build_osu(rfm.CompileOnlyRegressionTest):
    descr = 'Build osu'
    build_system = 'Autotools'
    build_prefix = variable(str)
    osu = fixture(fetch_osu, scope='session')
    @run_before('compile')
    def prepare_build(self):
        tarball = f"osu-micro-benchmarks-{self.osu.version}.tar.gz"
        
        self.build_prefix = ".".join(tarball.split(".")[:3])
        fullpath = os.path.join(self.osu.stagedir, tarball)
        self.prebuild_cmds = [
            f'cp {fullpath} {self.stagedir}',
            f'tar xzf {tarball}',
            f'cd {self.build_prefix}',
            f'module load craype',
            f'module load PrgEnv-cray'
        ]
        self.build_system.max_concurrency = 8
        self.postbuild_cmds = ['make install']
        self.build_system.config_opts = ["CC=$(which mpicc)","CCX=$(which mpicxx)",f"--prefix={self.stagedir}"]

        
        
    
