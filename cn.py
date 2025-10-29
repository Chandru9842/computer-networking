import random
import matplotlib.pyplot as plt

# Parameters
num_devices = 50
bandwidth_limit = 1000  # packets per second
simulation_time = 100  # seconds

# Algorithms (dummy congestion control behavior)
algorithms = ["Reno", "Cubic", "BBR"]
results = {alg: [] for alg in algorithms}

for alg in algorithms:
    packets_sent = 0
    packets_dropped = 0
    rate = 20  # initial send rate per device

    for t in range(simulation_time):
        load = num_devices * rate
        if load > bandwidth_limit:
            # congestion occurs
            packets_dropped += (load - bandwidth_limit)
            if alg == "Reno":
                rate *= 0.7
            elif alg == "Cubic":
                rate *= 0.85
            elif alg == "BBR":
                rate *= 0.95
        else:
            rate *= 1.05  # increase sending rate slowly
        packets_sent += min(load, bandwidth_limit)
        results[alg].append(packets_sent / (packets_dropped + 1))

# Plot results
for alg, performance in results.items():
    plt.plot(performance, label=alg)

plt.title("Simulated Performance of Congestion Control Algorithms")
plt.xlabel("Time (s)")
plt.ylabel("Throughput (packets successfully sent)")
plt.legend()
plt.grid(True)
plt.show()
