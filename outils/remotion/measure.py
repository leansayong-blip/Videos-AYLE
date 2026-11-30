import subprocess, sys, time, resource
t=time.time(); r=subprocess.run(sys.argv[1:], capture_output=True, text=True)
dt=time.time()-t; rss=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024
print((r.stdout+r.stderr)[-1800:]); print(f"RC={r.returncode} temps={dt:.1f}s pic_memoire_max_processus={rss:.0f}Mo")
