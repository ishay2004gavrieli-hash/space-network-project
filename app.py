from space_network_lib import (SpaceEntity, Packet, SpaceNetwork, TemporalInterferenceError,
                               DataCorruptedError, LinkTerminatedError, OutOfRangeError)
import time



class Satellite(SpaceEntity):
    def receive_signal(self, packet: Packet):
        print(f"[{self.name}] Received: {packet}.")


network = SpaceNetwork(level=3)
sat1 = Satellite("Sat1", 100)
sat2 = Satellite("Sat2", 200)
my_packet = Packet("Important Data", sat1, sat2)



class BrokenConnectionError(Exception):
    pass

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

        except LinkTerminatedError:
            print("lost Link")
            raise BrokenConnectionError()
        except OutOfRangeError:
            print("Target out of range")
            raise BrokenConnectionError()

try:
    transmission_attempt(my_packet)
except BrokenConnectionError:
    print("Transmission failed")