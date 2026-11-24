"""Apply resource limits in a fresh child before executing a trusted tool."""
import os, sys, resource
resource.setrlimit(resource.RLIMIT_CPU,(8,8))
resource.setrlimit(resource.RLIMIT_FSIZE,(4*1024*1024,4*1024*1024))
resource.setrlimit(resource.RLIMIT_AS,(400*1024*1024,400*1024*1024))
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
os.execvp(sys.argv[1],sys.argv[1:])
