/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_sort_string_tab.c                               :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/12 17:58:45 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/12 18:18:59 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <stdio.h>
#include <unistd.h>

int	ft_strcmp(char *s1, char *s2)
{
	int	i;

	i = 0;
	while (s1[i] != '\0' && s2[i] != '\0')
	{
		if (!(s1[i] == s2[i]))
		{
			return (s1[i] - s2[i]);
		}
		i++;
	}
	return (s1[i] - s2[i]);
}

void ft_sort_string_tab(char **tab)
{
    int i;
    int j;
    char *temp;

    i = 0;
    j = 0;
    while (i < 3 - 1)
    {
        j = 0 + i;
        while (j < 3)
        {
            if (ft_strcmp(tab[i], tab[j]) > 0)
            {
                temp = tab[i];
                tab[i] = tab[j];
                tab[j] = temp;
            }
            j++;
        }
        i++;
    }
    i = 0;
    j = 0;
    while (i < 3)
    {
        j = 0;
        while (tab[i][j])
        {
            write (1, &tab[i][j], 1);
            j++;
        }
        write (1, "\n", 1);
        i++;
    }
}

int main (void)
{
    char *tab[3] = {"Bonjour", "cava", "biendeouf"};
    ft_sort_string_tab(tab);
    return 0;
}
