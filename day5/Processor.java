import java.util.regex.*;
import java.util.*;

public class Processor {
    Pattern singleDigitPattern;
    Pattern multiplierPattern;
    Pattern divisorPattern;
    Pattern changePattern;
    Pattern octPattern;
    Pattern bkspPattern;

    public Processor() {
        this.singleDigitPattern = Pattern.compile("\\[(\\d)\\]");
        this.multiplierPattern = Pattern.compile("\\[\\*(\\d)\\]");
        this.divisorPattern = Pattern.compile("\\[/(\\d)\\]");
        this.changePattern = Pattern.compile("\\[(\\d)->(\\d)\\]");
        this.octPattern = Pattern.compile("\\[oct\\]");
        this.bkspPattern = Pattern.compile("\\[bksp\\]");
    }

    public Integer process_token(Integer current, String token) {
        Matcher singleDigitMatcher = this.singleDigitPattern.matcher(token);
        Matcher multiplierMatcher = this.multiplierPattern.matcher(token);
        Matcher divisorMatcher = this.divisorPattern.matcher(token);
        Matcher changeMatcher = this.changePattern.matcher(token);
        Matcher octMatcher = this.octPattern.matcher(token);
        Matcher bkspMatcher = this.bkspPattern.matcher(token);

        if (singleDigitMatcher.find()) {
            String num1 = singleDigitMatcher.group(1);
            if (current == 0) {
                return Integer.valueOf(num1);
            }
            return Integer.valueOf(String.valueOf(current) + String.valueOf(num1));
        }
        if (multiplierMatcher.find()){
            Integer num1 = Integer.valueOf(multiplierMatcher.group(1));
            return current * num1;
        }
        if (divisorMatcher.find()){
            Integer num1 = Integer.valueOf(divisorMatcher.group(1));
            return Math.floorDiv(current, num1);
        }
        if (changeMatcher.find()){
            String str1 = changeMatcher.group(1);
            String str2 = changeMatcher.group(2);
            String ret = String.valueOf(current);
            ret = ret.replace(str1, str2);
            return Integer.valueOf(ret);
        }
        if (octMatcher.find()){
            String oct = Integer.toOctalString(current);
            return Integer.parseInt(oct);
        }
        if (bkspMatcher.find()){
            if (String.valueOf(current).length() == 1) {
                return 0;
            }
            String str = String.valueOf(current);
            str = str.substring(0, str.length() - 1);
            return Integer.valueOf(str);
        }
        return -1;
    }
}