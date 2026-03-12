import simpy
import random

ARRIVAL_RATE = 50

def passenger(env, name, stage_1_id_check, stage_2_scans):
    arrival_time = env.now
    
    ### STAGE 1 - ID CHECK
    with stage_1_id_check.request() as req:
        yield req
        service_time = random.expovariate(1/0.75)
        yield env.timeout(service_time)
    
    ### STAGE 2 - SHORTEST Q
    shortest_queue = min(stage_2_scans, key=get_queue_length)
    with shortest_queue.request() as req:
        yield req
        service_time = random.uniform(0.5, 1.0)
        yield env.timeout(service_time)
    
    total_time = env.now - arrival_time
    wait_times.append(total_time)

def generate_arrivals(env, stage_1_id_check, stage_2_scans):
    count = 0
    while True:
        wait = random.expovariate(ARRIVAL_RATE)
        yield env.timeout(wait)
        count += 1
        env.process(passenger(env, f"passenger #{count}", stage_1_id_check, stage_2_scans))

def get_queue_length(stage_2_scans):
    return len(stage_2_scans.queue) + len(stage_2_scans.users)


print("\n--- Testing combinations ---")
for num_id in range(36, 40):
    for num_scan in range(36, 40):
        random.seed(123)
        wait_times = []
        
        env = simpy.Environment()
        id_check_stations = simpy.Resource(env, capacity=num_id)
        stage_2_scans = []
        for _ in range(num_scan):
            stage_2_scans.append(simpy.Resource(env, capacity=1))
        env.process(generate_arrivals(env, id_check_stations, stage_2_scans))
        env.run(until=1000)
        
        avg_time = sum(wait_times) / len(wait_times)
        status = "PASS" if avg_time < 15 else "FAIL"
        print(f"Stage-1 ID: {num_id}, Stage-2 Scan: {num_scan} -> Avg: {avg_time:.2f} min [{status}]")

print("\n--- Test 37/37 with different seeds --")
for seed in [123, 456, 789, 101, 202]:
    random.seed(seed)
    wait_times = []
    
    env = simpy.Environment()
    id_check_stations = simpy.Resource(env, capacity=37)
    stage_2_scans = []
    for _ in range(37):
        stage_2_scans.append(simpy.Resource(env, capacity=1))
    env.process(generate_arrivals(env, id_check_stations, stage_2_scans))
    env.run(until=1000)
    
    avg_time = sum(wait_times) / len(wait_times)
    status = "PASS" if avg_time < 15 else "FAIL"
    print(f"Seed {seed}: Avg: {avg_time:.2f} min [{status}]")

print("\n--- Test 38/38 with different seeds ---")
for seed in [123, 456, 789, 101, 202]:
    random.seed(seed)
    wait_times = []
    
    env = simpy.Environment()
    id_check_stations = simpy.Resource(env, capacity=38)
    stage_2_scans = []
    for _ in range(38):
        stage_2_scans.append(simpy.Resource(env, capacity=1))
    env.process(generate_arrivals(env, id_check_stations, stage_2_scans))
    env.run(until=1000)
    
    avg_time = sum(wait_times) / len(wait_times)
    status = "PASS" if avg_time < 15 else "FAIL"
    print(f"Seed {seed}: Avg: {avg_time:.2f} min [{status}]")