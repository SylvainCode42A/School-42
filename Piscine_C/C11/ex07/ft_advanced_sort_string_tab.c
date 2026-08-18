/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_advanced_sort_string_tab.c                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 12:42:46 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/13 13:07:01 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

int	ft_strcmp(char *s1, char *s2)
{
	int	i;

	i = 0;
	while (s1[i] && s2[i])
	{
		if (s1[i] != s2[i])
			return (s1[i] - s2[i]);
		i++;
	}
	return (s1[i] - s2[i]);
}

void ft_advanced_sort_string_tab(char **tab, int(*cmp)(char *, char *))
{
    int i;
    char *temp;
    int j;

    j = 0;
    i = 0;
    while (tab[i + 1])
    {
        j = 1 + i;
        while (tab[j])
        {
            if (cmp(tab[i], tab[j]) > 0)
            {
                temp = tab[i];
                tab[i] = tab[j];
                tab[j] = temp;
            }
            j++;   
        }
        i++;
    }
}

int main (void)
{
    char *tab[4] = {"Bonjour", "cava", "biendeouf", 0};
    ft_advanced_sort_string_tab(tab, &ft_strcmp);
    return 0;
}
