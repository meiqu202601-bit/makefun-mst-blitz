import os


def main():
    input_dir = "/input"
    input_name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, input_name), "rb") as f:
        data = f.read()

    values = list(map(int, data.split()))
    n, m = values[0], values[1]

    if n == 1:
        answer = 0
    else:
        edges = list(zip(values[4::3], values[2::3], values[3::3]))
        edges.sort()
        parent = list(range(n))
        size = [1] * n

        total = 0
        taken = 0
        for w, u, v in edges:
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == n - 1:
                    break
        answer = total if taken == n - 1 else -1

    input_id = input_name.rsplit(".", 1)[0]
    with open("/output/" + input_id + ".out", "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
