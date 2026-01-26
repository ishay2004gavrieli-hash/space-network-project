from space_network_lib import SpaceEntity,Packet,SpaceNetwork,TemporalInterferenceError, DataCorruptedError
import time

class Satellite(SpaceEntity):
    def receive_signal(self, packet: Packet):
        print(f"[{self.name}] Received: {packet}.")

network = SpaceNetwork(level=2)
sat1 = Satellite("Sat1", 100)
sat2 = Satellite("Sat2", 200)
packet = Packet("hello from sat 1",sat1,sat2)
my_packet = Packet("Important Data",sat1,sat2)

def transmission_attempt(packet):
    while True:
        try:
            network.send(packet)
            break
        except TemporalInterferenceError:
            print("Interference, waiting...")
            time.sleep(2)


        except DataCorruptedError:

            print("Data corrupted, retrying...")

            continue
transmission_attempt(my_packet)

