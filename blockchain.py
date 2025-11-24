import hashlib
import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = (str(self.index) +
                        str(self.timestamp) +
                        str(self.data) +
                        str(self.previous_hash) +
                        str(self.nonce))
        
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()

        print(f"Block {self.index} mined with nonce = {self.nonce}")
        print("Hash:", self.hash, "\n")


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 1  
    def create_genesis_block(self):
        return Block(0, time.time(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        new_block = Block(len(self.chain),
                          time.time(),
                          data,
                          self.get_latest_block().hash)
        
        print("Mining new block...")
        new_block.mine_block(self.difficulty)

        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]

            if curr.hash != curr.calculate_hash():
                print("Hash mismatch at block", i)
                return False
            if curr.previous_hash != prev.hash:
                print("Previous hash incorrect at block", i)
                return False
            if not curr.hash.startswith("0" * self.difficulty):
                print("Difficulty rule broken at block", i)
                return False

        return True

    def print_chain(self):
        for block in self.chain:
            print("----- BLOCK START -----")
            print("Index:", block.index)
            print("Timestamp:", block.timestamp)
            print("Data:", block.data)
            print("Prev Hash:", block.previous_hash)
            print("Nonce:", block.nonce)
            print("Hash:", block.hash)
            print("----- BLOCK END -----\n")


if __name__ == "__main__":
    my_chain = Blockchain()

    my_chain.add_block("First real block data")
    my_chain.add_block("Second block goes here")
    my_chain.add_block("Some random info for block 3")

    print("\nFull Blockchain:")
    my_chain.print_chain()

    print("Chain valid?", my_chain.is_chain_valid())
    