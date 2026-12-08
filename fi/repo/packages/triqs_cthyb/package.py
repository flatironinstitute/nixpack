from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsCthyb(CMakePackage):
    """TRIQS continuous-time hybridization-expansion solver"""

    homepage = "https://triqs.github.io/cthyb"
    url      = "https://github.com/TRIQS/cthyb/releases/download/4.0.1/cthyb-4.0.1.tar.gz"

    version('4.0.1', sha256='5dea33eb5a7ebe4b72a90fa89ba6381bc1be79b9b9ae4386555b49b25470583e')
    version('4.0.0', sha256='eb88948035f616f5db426fc4503870568f877dc2b7cf82070d72836d575d5711')
    version('3.3.0', sha256='96635f2e2b6016a5f99e372aefc6bd7c5af7ef2ebe26c429bb1b479bc49b67ef')
    version('3.2.1', sha256='6f4cd36efcd19b0f1efbed2c9aa6d2640ef84f8fcf7b97675af8d54cdc327c9f')
    version('3.1.0', sha256='8d6d2c4d5b3928d062b72fad4ea9df9aae198e39dd9c1fd3cc5dc34a5019acc0')
    version('3.0.0', sha256='64970bfc73f5be819a87044411b4cc9e1f7996d122158c5c011046b7e1aec4e5')

    # TRIQS Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on('cmake', type='build')
    depends_on('mpi', type=('build', 'link'))
    depends_on('nfft', type=('build', 'link'))
    for v in ('3.0', '3.1', '3.2', '3.3', '4.0'):
        depends_on(f'triqs@{v}', type=('build', 'link'), when=f'@{v}')
    depends_on('python@3.7:', type=('build', 'link', 'run'))
    variant('complex', default=False, description='Build with complex number support')
    extends('python')

    def cmake_args(self):
        args = super().cmake_args()
        args.append('-DMeasureG2=ON')
        if self.spec.satisfies('+complex'):
            args.append('-DHybridisation_is_complex=ON')
            args.append('-DLocal_hamiltonian_is_complex=ON')

        return args
