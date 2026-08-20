1. Click the green **Use this template** button on GitHub $\rightarrow$ **Create a new repository**.

2. Name your repository (e.g., `lab-1`) and clone it locally:

```bash
git clone git@github.com:USERNAME/lab-1.git
cd os-lab-1
code .
```

3. Press `Ctrl + Shift + P` in VS Code.

4. Run **`Tasks: Run Task`** $\rightarrow$ select **`CMake: Configure`**.

**`F5`** invokes Ninja to compile changes and attaches `gdb` to `./build/app_bin`.
`Ctrl + Shift + B` runs `Ninja: Build`.

```bash
# Configure with sanitizers enabled
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug -DENABLE_SANITIZERS=ON

# Compile & run
ninja -C build
./build/app_bin
```