import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashSet;
import java.util.Set;
import java.util.ArrayDeque;
import java.util.Deque;

public class Main {
    public Set<Integer> result;
    public String[] tokens;
    public Deque<Pair> stack;
    public Processor myProcessor;
    public Boolean part2;

    record Pair(Integer number, Integer depth) {}

    public Main(Boolean part2) {
        this.result = new HashSet<Integer>();
        this.stack = new ArrayDeque<>();
        this.myProcessor = new Processor();
        
        this.stack.add(new Pair(0, 0));
        this.part2 = part2;

        try {
            String content = Files.readString(Path.of("input.txt"));
            this.tokens = content.split(" ");
            
        } catch(Exception e) { 
            e.printStackTrace();
        }
    }

    public void run() {
        while (this.stack.size() > 0) {
            Pair tuple = stack.pollFirst();
            Integer current = tuple.number;
            Integer depth = tuple.depth;

            if (!this.part2 && depth >= 3) {
                continue;
            }

            for (int i = 0; i<tokens.length; i++) {
                Integer next = myProcessor.process_token(current, tokens[i]);
                if (this.part2 && next > 9999) {
                    next = current;
                }
                if (!this.result.contains(next)) {
                    this.result.add(next);
                    
                    this.stack.addLast(new Pair(next, depth + 1));
                }
            }
        }
    }

    public void printResult() {
        int collect = 0;
        for (Integer i : this.result) {
            collect += i;
        }

        System.out.println(collect);
    }

    public static void main(String[] args) {
        Main part1 = new Main(false);
        part1.run();
        part1.printResult();

        Main part2 = new Main(true);
        part2.run();
        part2.printResult();
    }
}

// i hope i never write java ever again...