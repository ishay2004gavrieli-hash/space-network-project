from space_network_lib import *
import time

class BrokenConnectionError(Exception):
    pass

class Satellite(SpaceEntity):

    def receive_signal(self, packet: Packet):
        if isinstance(packet, RelayPacket):
            inner_packet = packet.data
            print(f"Unwrapping and forwarding to {inner_packet.receiver}")
            attempt_transmission(inner_packet)
        else:
            print(f"Final destination reached: {packet.data}")


class RelayPacket(Packet):
    def __init__(self, packet_to_relay, sender, proxy):
        super().__init__(data=packet_to_relay, sender=sender, receiver=proxy)
        self.sender = sender

    def __repr__(self):
        return f"RelayPacket (Relaying [{self.data}] to {self.receiver} from {self.sender})"




class Earth(SpaceEntity):
    def __init__(self):
        super().__init__(name="Earth", distance_from_earth=0)
    def receive_signal(self, packet: Packet):
        pass


def attempt_transmission(packet):
    space_network = SpaceNetwork(level=5)
    while True:
        try:
            space_network.send(packet)
        except TemporalInterferenceError:
            print("Interference, waiting...")
            time.sleep(2)
        except DataCorruptedError:
            print("Data corrupted, retrying...")
        except LinkTerminatedError:
            print("Link lost")
            raise BrokenConnectionError
        except OutOfRangeError:
            print("Satellite is out of range")
            raise BrokenConnectionError

        else:
            break



earth = Earth()
sat1 = Satellite("Sat-1", 100)
sat2 = Satellite("Sat-2", 200)
sat3 = Satellite("Sat-3", 300)
sat4 = Satellite("Sat-4", 400)

p_final = Packet("Hi from Earth!!!", sat3 , sat4)
p_earth_to_sat3 = RelayPacket(RelayPacket(RelayPacket(p_final, sat2, sat3), sat1, sat2), earth ,sat1)


message = p_earth_to_sat3


try:
    attempt_transmission(message)
except BrokenConnectionError:
    print("Transmission failed")





