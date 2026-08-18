/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   do-op.c                                            :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/12 16:32:47 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/12 17:57:04 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

void	ft_putnbr(int n)
{
	long	nb;
	char	c;

	nb = n;
	if (nb < 0)
	{
		write(1, "-", 1);
		nb = -nb;
	}
	if (nb >= 10)
		ft_putnbr(nb / 10);
	c = (nb % 10) + '0';
	write(1, &c, 1);
}

int	ft_atoi(char *str)
{
	int	result;
	int	sign;
	int	i;

	sign = 1;
	i = 0;
	result = 0;
	while (str[i] == '-' || str[i] == '+')
	{
		if (str[i] == '-')
		{
			sign *= -1;
		}
		i++;
	}
	while (str[i] >= '0' && str[i] <= '9')
	{
		result = result * 10 + (str[i] - '0');
		i++;
	}
	return (sign * result);
}

int plus(int value1, int value2, char sign)
{
    if (sign == '+')
        return value1 + value2;
    return 0;
}

int moins(int value1, int value2, char sign)
{
    if (sign == '-')  
        return value1 - value2;
    return 0;
}

int modulo(int value1, int value2, char sign)
{
    if (sign == '%')
    {
        if (value2 == 0)
        {
            write (1, "Stop : modulo by zero", 21);
            return 0;
        }
        else
            return value1 % value2;
    }
    return 0;
}

int diviser(int value1, int value2, char sign)
{
    if (sign == '/')
    {
        if (value2 == 0)
        {
            write (1, "Stop : division by zero", 23);
            return 0;
        }
        else
            return value1 / value2;
    }
    return 0;
}

int ft_do_op(char **tab, int length, int(*f)(char *))
{
    int value1;
    int value2;
    int result;
    char sign;

    sign = tab[1][0];
    value1 = f(tab[0]);
    value2 = f(tab[2]);
    result = 0;

    result += plus(value1, value2, sign);
    result += moins(value1, value2, sign);
    result += modulo(value1, value2, sign);
    result += diviser(value1, value2, sign);
    return result;
}

int main(int argc, char **argv)
{
    char *tab[3];
    int i;
    int result;

    result = 0;
    i = 0;
    if (argc != 4)
    {
        write (1, "0\n", 2);
        return 0;
    }
    while (i < 3)
    {
        tab[i] = argv[i + 1];
        i++;
    }
    result = ft_do_op(tab, 3, &ft_atoi);
    ft_putnbr(result);
    write (1, "\n", 1);
    return 0;
}
