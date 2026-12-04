# Compilacao oficial: g++ -std=c++17 -O2 (mesmas flags usadas nos experimentos)
CXX      = g++
CXXFLAGS = -std=c++17 -O2
BIN      = bin

PROGS = $(BIN)/1088_forcabruta $(BIN)/1088_divisaoeconquista \
        $(BIN)/2095_bruta $(BIN)/2095_quadratica $(BIN)/2095_gulosa \
        $(BIN)/1034_Ingenuo $(BIN)/1034_Guloso $(BIN)/1034_PD \
        $(BIN)/1088_ciclos $(BIN)/1034_PDLimitada

all: $(PROGS)

$(BIN):
	mkdir -p $(BIN)

$(BIN)/1088_%: 1088/%.cpp | $(BIN)
	$(CXX) $(CXXFLAGS) $< -o $@
$(BIN)/2095_%: 2095/%.cpp | $(BIN)
	$(CXX) $(CXXFLAGS) $< -o $@
$(BIN)/1034_%: 1034/1034_%.cpp | $(BIN)
	$(CXX) $(CXXFLAGS) $< -o $@

clean:
	rm -rf $(BIN)

.PHONY: all clean
